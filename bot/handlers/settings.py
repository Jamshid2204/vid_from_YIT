"""Handlers for /language, /premium, and language selection callbacks."""

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from bot.db import crud
from bot.db.session import get_async_session_factory
from bot.i18n import SUPPORTED_LANGUAGES, get_text
from bot.keyboards import build_language_keyboard

router = Router(name="settings")


@router.message(Command("language"))
async def handle_language_command(
    message: Message,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Prompt user to select their preferred interface language."""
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
        text=get_text("choose_language", lang),
        reply_markup=build_language_keyboard(),
    )


@router.callback_query(F.data.startswith("lang:"))
async def handle_language_callback(
    callback: CallbackQuery,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Persist selected language and confirm in the chosen language."""
    if callback.data is None:
        return

    chosen_lang = callback.data.split(":", maxsplit=1)[1]
    if chosen_lang not in SUPPORTED_LANGUAGES:
        await callback.answer()
        return

    factory = session_factory or get_async_session_factory()
    async with factory() as session:
        await crud.get_or_create_user(
            session=session,
            telegram_id=callback.from_user.id,
            username=callback.from_user.username,
            language=chosen_lang,
        )
        await crud.update_user_language(
            session=session,
            telegram_id=callback.from_user.id,
            language=chosen_lang,
        )

    confirmation = f"{get_text('language_updated', chosen_lang)}\n\n{get_text('welcome_ready', chosen_lang)}"
    if callback.message is not None:
        await callback.message.edit_text(text=confirmation)
    await callback.answer()


@router.message(Command("premium"))
async def handle_premium_command(
    message: Message,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Display Premium subscription information."""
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

    await message.answer(text=get_text("premium_info", lang), parse_mode="HTML")
