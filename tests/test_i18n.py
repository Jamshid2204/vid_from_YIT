"""Tests for localization helpers and media caption formatting."""

from bot.i18n import format_media_caption, get_text


def test_format_media_caption_includes_bot_name_and_url() -> None:
    """Media caption should display the bot name and video URL instead of generic success text."""
    caption = format_media_caption(
        bot_name="VideoBot (@video_dl_bot)",
        url="https://youtu.be/dQw4w9WgXcQ",
        lang="uz",
    )
    assert "VideoBot (@video_dl_bot)" in caption
    assert "https://youtu.be/dQw4w9WgXcQ" in caption
    assert get_text("success", "uz") not in caption


def test_format_media_caption_preserves_fallback_notice_and_truncates() -> None:
    """Audio fallback should retain the size notice and respect Telegram's 1024-char limit."""
    long_url = "https://youtu.be/abc?" + ("x=1&" * 400)
    caption = format_media_caption(
        bot_name="@video_dl_bot",
        url=long_url,
        lang="en",
        fallback_to_audio=True,
    )
    assert get_text("file_too_large", "en") in caption
    assert "@video_dl_bot" in caption
    assert len(caption) <= 1024
