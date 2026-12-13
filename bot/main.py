"""Telegram bot application entrypoint."""

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.config import get_settings
from bot.db.session import get_async_session_factory
from bot.handlers import get_main_router
from bot.services.file_cleaner import ensure_download_dir


def configure_logging() -> None:
    """Configure application-wide logging format and level."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def init_sentry(dsn: str) -> None:
    """Initialize Sentry error reporting when DSN is configured."""
    if not dsn:
        return
    import sentry_sdk

    sentry_sdk.init(dsn=dsn, traces_sample_rate=0.1)


def create_dispatcher() -> Dispatcher:
    """Create and wire up the aiogram Dispatcher."""
    dispatcher = Dispatcher()
    dispatcher["session_factory"] = get_async_session_factory()
    dispatcher.include_router(get_main_router())
    return dispatcher


async def run_bot() -> None:
    """Start the Telegram bot polling loop."""
    configure_logging()
    settings = get_settings()

    if not settings.BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured. Set it in .env before starting the bot.")

    init_sentry(settings.SENTRY_DSN)
    ensure_download_dir(settings.DOWNLOAD_DIR)

    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dispatcher = create_dispatcher()

    try:
        await dispatcher.start_polling(bot)
    finally:
        await bot.session.close()


def main() -> None:
    """Synchronous CLI entrypoint."""
    asyncio.run(run_bot())


if __name__ == "__main__":
    main()
