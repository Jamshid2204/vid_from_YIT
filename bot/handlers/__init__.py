"""Bot router registration."""

from aiogram import Router

from bot.handlers.download import router as download_router
from bot.handlers.settings import router as settings_router
from bot.handlers.start import router as start_router


def get_main_router() -> Router:
    """Create and configure the root router with all sub-routers."""
    root = Router(name="root")
    root.include_router(start_router)
    root.include_router(settings_router)
    root.include_router(download_router)
    return root
