"""Tests for aiogram bot handlers."""

from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from bot.db import crud
from bot.handlers.download import handle_quality_callback, handle_url_message
from bot.handlers.settings import (
    handle_language_callback,
    handle_language_command,
    handle_premium_command,
)
from bot.handlers.start import handle_help, handle_start, handle_stats
from bot.i18n import get_text
from bot.main import create_dispatcher


def _make_message(text: str, user_id: int = 12345, username: str = "tester") -> SimpleNamespace:
    return SimpleNamespace(
        text=text,
        chat=SimpleNamespace(id=user_id),
        from_user=SimpleNamespace(id=user_id, username=username),
        message_id=99,
        answer=AsyncMock(),
        edit_text=AsyncMock(),
    )


def _make_callback(data: str, user_id: int = 12345, username: str = "tester") -> SimpleNamespace:
    msg = _make_message("", user_id=user_id, username=username)
    return SimpleNamespace(
        data=data,
        from_user=SimpleNamespace(id=user_id, username=username),
        message=msg,
        answer=AsyncMock(),
    )


async def test_start_and_help_handlers(
    db_session_factory: async_sessionmaker[AsyncSession],
) -> None:
    """/start and /help should register the user and reply with localized text."""
    start_msg = _make_message("/start", user_id=101)
    await handle_start(start_msg, session_factory=db_session_factory)
    start_msg.answer.assert_awaited_once()
    assert get_text("start", "uz") in start_msg.answer.call_args.kwargs["text"]

    help_msg = _make_message("/help", user_id=101)
    await handle_help(help_msg, session_factory=db_session_factory)
    help_msg.answer.assert_awaited_once()
    assert "YouTube" in help_msg.answer.call_args.kwargs["text"]


async def test_language_command_and_callback_update_user_language(
    db_session_factory: async_sessionmaker[AsyncSession],
) -> None:
    """/language prompt and language callback should persist the choice in the DB."""
    lang_msg = _make_message("/language", user_id=202)
    await handle_language_command(lang_msg, session_factory=db_session_factory)
    lang_msg.answer.assert_awaited_once()

    callback = _make_callback("lang:en", user_id=202)
    await handle_language_callback(callback, session_factory=db_session_factory)

    callback.message.edit_text.assert_awaited_once()
    callback.answer.assert_awaited_once()

    async with db_session_factory() as session:
        user = await crud.get_user_by_telegram_id(session, 202)
        assert user is not None
        assert user.language == "en"


async def test_premium_and_stats_handlers(
    db_session_factory: async_sessionmaker[AsyncSession],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """/premium should reply with info; /stats should restrict non-admins and serve admins."""
    premium_msg = _make_message("/premium", user_id=250)
    await handle_premium_command(premium_msg, session_factory=db_session_factory)
    premium_msg.answer.assert_awaited_once()
    assert "Premium" in premium_msg.answer.call_args.kwargs["text"]

    monkeypatch.setenv("ADMIN_IDS", "999")
    from bot.config import get_settings

    get_settings.cache_clear()
    try:
        non_admin_msg = _make_message("/stats", user_id=250)
        await handle_stats(non_admin_msg, session_factory=db_session_factory)
        assert non_admin_msg.answer.call_args.kwargs["text"] == get_text("admin_only", "uz")

        admin_msg = _make_message("/stats", user_id=999)
        await handle_stats(admin_msg, session_factory=db_session_factory)
        assert "2" in admin_msg.answer.call_args.kwargs["text"]
    finally:
        get_settings.cache_clear()


async def test_invalid_url_message_returns_helpful_error(
    db_session_factory: async_sessionmaker[AsyncSession],
) -> None:
    """Unsupported text/links should trigger the localized invalid_link message."""
    msg = _make_message("https://example.com/not-supported", user_id=303)
    await handle_url_message(msg, session_factory=db_session_factory)

    msg.answer.assert_awaited_once()
    assert msg.answer.call_args.kwargs["text"] == get_text("invalid_link", "uz")


async def test_daily_limit_blocks_excess_free_downloads(
    db_session_factory: async_sessionmaker[AsyncSession],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Free users exceeding FREE_DAILY_LIMIT should receive the limit notification."""
    monkeypatch.setenv("FREE_DAILY_LIMIT", "1")
    from bot.config import get_settings

    get_settings.cache_clear()
    try:
        first_msg = _make_message("https://youtu.be/dQw4w9WgXcQ", user_id=350)
        await handle_url_message(first_msg, session_factory=db_session_factory)
        assert "reply_markup" in first_msg.answer.call_args.kwargs

        second_msg = _make_message("https://youtu.be/dQw4w9WgXcQ", user_id=350)
        await handle_url_message(second_msg, session_factory=db_session_factory)
        assert second_msg.answer.call_args.kwargs["text"] == get_text("daily_limit_reached", "uz")
    finally:
        get_settings.cache_clear()


async def test_valid_url_and_quality_callback_enqueues_task(
    db_session_factory: async_sessionmaker[AsyncSession],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Sending a valid URL and choosing 720p should create a Download row and enqueue Celery."""
    enqueue_mock = AsyncMock()
    monkeypatch.setattr("bot.handlers.download.enqueue_download_task", enqueue_mock)

    url_msg = _make_message("https://youtu.be/dQw4w9WgXcQ", user_id=404)
    await handle_url_message(url_msg, session_factory=db_session_factory)

    url_msg.answer.assert_awaited_once()
    markup = url_msg.answer.call_args.kwargs["reply_markup"]
    first_callback_data = markup.inline_keyboard[0][0].callback_data
    assert first_callback_data.startswith("dl:")

    callback = _make_callback(first_callback_data, user_id=404)
    await handle_quality_callback(callback, session_factory=db_session_factory)

    callback.message.edit_text.assert_awaited_once_with(text=get_text("downloading", "uz"))
    enqueue_mock.assert_awaited_once()
    assert enqueue_mock.call_args.kwargs["url"] == "https://youtu.be/dQw4w9WgXcQ"
    assert enqueue_mock.call_args.kwargs["platform_value"] == "youtube"
    assert enqueue_mock.call_args.kwargs["quality"] == "720p"


def test_create_dispatcher_registers_routers() -> None:
    """create_dispatcher should wire sub-routers without requiring a live bot token."""
    dispatcher = create_dispatcher()
    assert len(dispatcher.sub_routers) == 1
    assert dispatcher.sub_routers[0].name == "root"
