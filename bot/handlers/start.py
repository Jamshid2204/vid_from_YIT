"""Handlers for /start, /help, and /stats commands."""

from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from bot.config import get_settings
from bot.db import crud
from bot.db.session import get_async_session_factory
from bot.i18n import get_text
from bot.keyboards import build_language_keyboard

router = Router(name="start")


@router.message(CommandStart())
async def handle_start(
    message: Message,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Register user if needed and send welcome message with language selector."""
    if message.from_user is None:
        return

    factory = session_factory or get_async_session_factory()
    async with factory() as session:
        user, _ = await crud.get_or_create_user(
            session=session,
            telegram_id=message.from_user.id,
            username=message.from_user.username,
        )
        lang = user.language

    await message.answer(
        text=get_text("start", lang),
        reply_markup=build_language_keyboard(),
    )


@router.message(Command("help"))
async def handle_help(
    message: Message,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Send supported platforms and command reference."""
    if message.from_user is None:
        return

    factory = session_factory or get_async_session_factory()
    async with factory() as session:
        user, _ = await crud.get_or_create_user(
            session=session,
            telegram_id=message.from_user.id,
            username=message.from_user.username,
        )
        lang = user.language

    await message.answer(text=get_text("help", lang), parse_mode="HTML")


@router.message(Command("stats"))
async def handle_stats(
    message: Message,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Show aggregated bot usage statistics to configured administrators."""
    if message.from_user is None:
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

        if message.from_user.id not in settings.ADMIN_IDS:
            await message.answer(text=get_text("admin_only", lang))
            return

        stats = await crud.get_bot_stats(session)

    await message.answer(
        text=get_text(
            "stats_template",
            lang,
            users_count=stats.users_count,
            total_downloads=stats.total_downloads,
            done_downloads=stats.done_downloads,
            error_downloads=stats.error_downloads,
        ),
        parse_mode="HTML",
    )
