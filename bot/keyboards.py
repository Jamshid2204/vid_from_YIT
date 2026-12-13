"""Inline keyboard builders for bot interactions."""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from bot.i18n import LANGUAGE_LABELS, get_text


def build_language_keyboard() -> InlineKeyboardMarkup:
    """Build inline keyboard for choosing interface language."""
    buttons = [
        InlineKeyboardButton(text=label, callback_data=f"lang:{code}")
        for code, label in LANGUAGE_LABELS.items()
    ]
    return InlineKeyboardMarkup(inline_keyboard=[buttons])


def build_quality_keyboard(download_id: int, lang: str) -> InlineKeyboardMarkup:
    """Build inline keyboard for selecting video quality or audio extraction."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎬 720p", callback_data=f"dl:{download_id}:720p"),
                InlineKeyboardButton(text="🎬 1080p", callback_data=f"dl:{download_id}:1080p"),
            ],
            [
                InlineKeyboardButton(
                    text=get_text("btn_audio", lang),
                    callback_data=f"dl:{download_id}:audio",
                )
            ],
        ]
    )
