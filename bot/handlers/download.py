"""Handlers for incoming video URLs and quality selection callbacks."""

import asyncio
import logging

from aiogram import F, Router
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from bot.config import get_settings
from bot.db import crud
from bot.db.models import DownloadStatus
from bot.db.session import get_async_session_factory
from bot.i18n import get_text
from bot.keyboards import build_quality_keyboard
from bot.services.url_detector import detect_video_url

logger = logging.getLogger(__name__)

router = Router(name="download")

_VALID_QUALITIES = frozenset({"720p", "1080p", "audio"})


async def enqueue_download_task(
    download_id: int,
    chat_id: int,
    status_message_id: int,
    url: str,
    platform_value: str,
    quality: str,
    audio_only: bool,
    lang: str,
) -> None:
    """Dispatch media download work to the Celery queue without blocking the event loop."""
    from worker.tasks import process_video_download

    await asyncio.to_thread(
        process_video_download.delay,
        download_id=download_id,
        chat_id=chat_id,
        status_message_id=status_message_id,
        url=url,
        platform_value=platform_value,
        quality=quality,
        audio_only=audio_only,
        lang=lang,
    )


@router.message(F.text & ~F.text.startswith("/"))
async def handle_url_message(
    message: Message,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Detect supported video links, check daily limits, and offer format selection."""
    if message.from_user is None or message.text is None:
        return

    settings = get_settings()
    factory = session_factory or get_async_session_factory()

    async with factory() as session:
        user, _ = await crud.get_or_create_user(
            session=session,
            telegram_id=message.from_user.id,
            username=message.from_user.username,
        )
        lang = user.language

        detected = detect_video_url(message.text)
        if detected is None:
            await message.answer(text=get_text("invalid_link", lang))
            return

        if not user.is_premium:
            today_count = await crud.count_user_downloads_today(session, user.id)
            if today_count >= settings.FREE_DAILY_LIMIT:
                await message.answer(text=get_text("daily_limit_reached", lang))
                return

        download = await crud.create_download(
            session=session,
            user_id=user.id,
            url=detected.url,
            platform=detected.platform.value,
            status=DownloadStatus.PENDING,
        )

    await message.answer(
        text=get_text("choose_quality", lang),
        reply_markup=build_quality_keyboard(download_id=download.id, lang=lang),
    )


@router.callback_query(F.data.startswith("dl:"))
async def handle_quality_callback(
    callback: CallbackQuery,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Enqueue Celery download job after user selects video quality or audio."""
    if callback.data is None or callback.message is None:
        return

    parts = callback.data.split(":", maxsplit=2)
    if len(parts) != 3:
        await callback.answer()
        return

    _, raw_download_id, selected_format = parts
    if not raw_download_id.isdigit() or selected_format not in _VALID_QUALITIES:
        await callback.answer()
        return

    download_id = int(raw_download_id)
    factory = session_factory or get_async_session_factory()

    async with factory() as session:
        user, _ = await crud.get_or_create_user(
            session=session,
            telegram_id=callback.from_user.id,
            username=callback.from_user.username,
        )
        lang = user.language
        download = await crud.get_download_by_id(session, download_id)
        if download is None or download.user_id != user.id:
            await callback.answer()
            return

    await callback.message.edit_text(text=get_text("downloading", lang))
    await callback.answer()

    audio_only = selected_format == "audio"
    quality = "720p" if audio_only else selected_format

    try:
        await enqueue_download_task(
            download_id=download.id,
            chat_id=callback.message.chat.id,
            status_message_id=callback.message.message_id,
            url=download.url,
            platform_value=download.platform,
            quality=quality,
            audio_only=audio_only,
            lang=lang,
        )
    except Exception as exc:
        logger.exception("Failed to enqueue download task %s: %s", download.id, exc)
        async with factory() as session:
            await crud.update_download_status(session, download.id, DownloadStatus.ERROR)
        await callback.message.edit_text(text=get_text("download_failed", lang))
