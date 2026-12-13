"""Service layer exports."""

from bot.services.downloader import (
    DownloaderError,
    DownloadResult,
    FileTooLargeError,
    MediaDownloader,
    MediaMetadata,
    MediaUnavailableError,
)
from bot.services.file_cleaner import (
    cleanup_expired_files,
    ensure_download_dir,
    remove_file_safe,
)
from bot.services.url_detector import (
    DetectedURL,
    Platform,
    contains_url,
    detect_platform,
    detect_video_url,
    extract_url,
)

__all__ = [
    "Platform",
    "DetectedURL",
    "extract_url",
    "detect_platform",
    "detect_video_url",
    "contains_url",
    "ensure_download_dir",
    "remove_file_safe",
    "cleanup_expired_files",
    "MediaDownloader",
    "MediaMetadata",
    "DownloadResult",
    "DownloaderError",
    "MediaUnavailableError",
    "FileTooLargeError",
]
