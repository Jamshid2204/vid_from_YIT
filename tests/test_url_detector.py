"""Tests for URL extraction and platform detection."""

import pytest

from bot.services.url_detector import (
    Platform,
    contains_url,
    detect_platform,
    detect_video_url,
    extract_url,
)


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://www.youtube.com/watch?v=dQw4w9WgXcQ", Platform.YOUTUBE),
        ("https://youtube.com/watch?v=dQw4w9WgXcQ&t=12s", Platform.YOUTUBE),
        ("https://m.youtube.com/watch?v=abc123_XYZ", Platform.YOUTUBE),
        ("https://youtu.be/dQw4w9WgXcQ", Platform.YOUTUBE),
        ("https://www.youtube.com/shorts/abc123XYZ", Platform.YOUTUBE),
        ("https://www.instagram.com/reel/CxYz123_ab/", Platform.INSTAGRAM),
        ("https://instagram.com/p/CxYz123_ab", Platform.INSTAGRAM),
        ("https://www.instagram.com/reels/CxYz123_ab/", Platform.INSTAGRAM),
        ("https://www.tiktok.com/@username/video/7312345678901234567", Platform.TIKTOK),
        ("https://vm.tiktok.com/ZM6abc123/", Platform.TIKTOK),
        ("https://vt.tiktok.com/ZSNabc123/", Platform.TIKTOK),
    ],
)
def test_detect_platform_supported_urls(url: str, expected: Platform) -> None:
    """Supported YouTube, Instagram, and TikTok URLs should resolve to the right platform."""
    assert detect_platform(url) == expected


@pytest.mark.parametrize(
    "url",
    [
        "https://example.com/watch?v=123",
        "https://notyoutube.com/watch?v=123",
        "https://evil-tiktok.com/@user/video/123",
        "https://instagram.com/username/",
        "just some text without a link",
    ],
)
def test_detect_platform_rejects_unsupported_urls(url: str) -> None:
    """Unsupported or lookalike URLs should return None."""
    assert detect_platform(url) is None


def test_extract_url_from_surrounding_text() -> None:
    """URL extractor should isolate links and trim trailing punctuation."""
    text = "Watch this cool video: https://youtu.be/dQw4w9WgXcQ!"
    assert extract_url(text) == "https://youtu.be/dQw4w9WgXcQ"
    assert contains_url(text) is True


def test_detect_video_url_returns_detected_dataclass() -> None:
    """detect_video_url should return both the cleaned URL and matched platform."""
    result = detect_video_url("Check https://vm.tiktok.com/ZM6abc123/.")
    assert result is not None
    assert result.url == "https://vm.tiktok.com/ZM6abc123/"
    assert result.platform == Platform.TIKTOK
