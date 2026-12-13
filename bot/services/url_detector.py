"""URL extraction and platform detection for YouTube, Instagram, and TikTok."""

import re
from dataclasses import dataclass
from enum import StrEnum


class Platform(StrEnum):
    """Supported video platforms."""

    YOUTUBE = "youtube"
    INSTAGRAM = "instagram"
    TIKTOK = "tiktok"


@dataclass(frozen=True)
class DetectedURL:
    """Normalized URL with its matched platform."""

    url: str
    platform: Platform


_GENERIC_URL_RE = re.compile(r"https?://[^\s<>\"']+", re.IGNORECASE)

_PLATFORM_PATTERNS: dict[Platform, re.Pattern[str]] = {
    Platform.YOUTUBE: re.compile(
        r"^https?://(?:(?:www|m|music)\.)?"
        r"(?:youtube\.com/(?:watch\?[^\s]*v=[\w-]+|shorts/[\w-]+|live/[\w-]+|embed/[\w-]+)|"
        r"youtu\.be/[\w-]+)(?:[?&#/][^\s]*)?$",
        re.IGNORECASE,
    ),
    Platform.INSTAGRAM: re.compile(
        r"^https?://(?:www\.)?instagram\.com/"
        r"(?:p|reel|reels|tv)/[\w-]+(?:/[^\s]*)?$",
        re.IGNORECASE,
    ),
    Platform.TIKTOK: re.compile(
        r"^https?://(?:(?:www|m)\.)?"
        r"(?:tiktok\.com/@[\w.-]+/video/\d+|"
        r"tiktok\.com/t/[\w-]+|"
        r"(?:vm|vt)\.tiktok\.com/[\w-]+)(?:[?&#/][^\s]*)?$",
        re.IGNORECASE,
    ),
}


def extract_url(text: str) -> str | None:
    """Extract the first HTTP/HTTPS URL from ``text``, stripping trailing punctuation."""
    if not text:
        return None
    match = _GENERIC_URL_RE.search(text.strip())
    if match is None:
        return None
    return match.group(0).rstrip(".,!?;:)>]")


def contains_url(text: str) -> bool:
    """Return True if ``text`` appears to contain any HTTP/HTTPS URL."""
    return extract_url(text) is not None


def detect_platform(url: str) -> Platform | None:
    """Identify the supported platform for ``url``, or return None if unsupported."""
    cleaned = url.strip()
    for platform, pattern in _PLATFORM_PATTERNS.items():
        if pattern.match(cleaned):
            return platform
    return None


def detect_video_url(text: str) -> DetectedURL | None:
    """Extract a URL from ``text`` and return it with its detected platform."""
    url = extract_url(text)
    if url is None:
        return None
    platform = detect_platform(url)
    if platform is None:
        return None
    return DetectedURL(url=url, platform=platform)
