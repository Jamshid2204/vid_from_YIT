"""Media metadata extraction and download wrapper around yt-dlp."""

from dataclasses import dataclass
from pathlib import Path
from typing import Any
from uuid import uuid4

from bot.services.file_cleaner import ensure_download_dir, remove_file_safe
from bot.services.url_detector import Platform

QUALITY_HEIGHT_MAP: dict[str, int] = {
    "360p": 360,
    "720p": 720,
    "1080p": 1080,
}

_UNAVAILABLE_MARKERS: tuple[str, ...] = (
    "private",
    "unavailable",
    "removed",
    "not available",
    "login required",
    "sign in",
    "does not exist",
)


class DownloaderError(Exception):
    """Base error raised by the media downloader service."""


class MediaUnavailableError(DownloaderError):
    """Raised when media is private, deleted, or otherwise unavailable."""


class FileTooLargeError(DownloaderError):
    """Raised when the downloaded file exceeds the configured size limit."""


@dataclass(frozen=True)
class MediaMetadata:
    """Normalized metadata for a downloadable media item."""

    url: str
    platform: Platform
    title: str
    duration: int | None
    thumbnail: str | None


@dataclass(frozen=True)
class DownloadResult:
    """Outcome of a completed download operation."""

    file_path: Path
    title: str
    filesize: int
    is_audio: bool
    platform: Platform
    fallback_to_audio: bool = False


def _is_unavailable_error(message: str) -> bool:
    lowered = message.lower()
    return any(marker in lowered for marker in _UNAVAILABLE_MARKERS)


class MediaDownloader:
    """Thin abstraction over external download engines (yt-dlp).

    Keeping third-party downloader configuration isolated here prevents tight
    coupling across handlers and Celery tasks when yt-dlp options evolve.
    """

    def __init__(self, download_dir: Path, max_size_bytes: int = 50 * 1024 * 1024) -> None:
        self.download_dir = ensure_download_dir(download_dir)
        self.max_size_bytes = max_size_bytes

    def _build_base_opts(self) -> dict[str, Any]:
        return {
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "restrictfilenames": True,
            "socket_timeout": 30,
        }

    def _create_ydl(self, opts: dict[str, Any]) -> Any:
        # Lazy import isolates external library dependency and simplifies testing.
        import yt_dlp

        return yt_dlp.YoutubeDL(opts)

    def get_metadata(self, url: str, platform: Platform) -> MediaMetadata:
        """Fetch metadata for ``url`` without downloading the media file."""
        opts = {**self._build_base_opts(), "skip_download": True}
        try:
            with self._create_ydl(opts) as ydl:
                info = ydl.extract_info(url, download=False)
        except Exception as exc:
            if _is_unavailable_error(str(exc)):
                raise MediaUnavailableError(str(exc)) from exc
            raise DownloaderError(f"Failed to fetch metadata: {exc}") from exc

        if not info:
            raise MediaUnavailableError("No metadata returned for URL")

        return MediaMetadata(
            url=url,
            platform=platform,
            title=str(info.get("title") or "Video"),
            duration=info.get("duration"),
            thumbnail=info.get("thumbnail"),
        )

    def _run_download(self, url: str, quality: str, audio_only: bool) -> tuple[Path, str, int]:
        job_prefix = uuid4().hex[:12]
        outtmpl = str(self.download_dir / f"{job_prefix}_%(id)s.%(ext)s")
        opts = {
            **self._build_base_opts(),
            "outtmpl": outtmpl,
        }

        if audio_only:
            opts["format"] = "bestaudio/best"
            opts["postprocessors"] = [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ]
        else:
            max_height = QUALITY_HEIGHT_MAP.get(quality, 720)
            opts["format"] = (
                f"bestvideo[height<={max_height}][ext=mp4]+bestaudio[ext=m4a]/"
                f"best[height<={max_height}][ext=mp4]/best[height<={max_height}]/best"
            )
            opts["merge_output_format"] = "mp4"

        try:
            with self._create_ydl(opts) as ydl:
                info = ydl.extract_info(url, download=True)
                if not info:
                    raise MediaUnavailableError("Empty info returned during download")
                prepared = Path(ydl.prepare_filename(info))
        except MediaUnavailableError:
            raise
        except Exception as exc:
            if _is_unavailable_error(str(exc)):
                raise MediaUnavailableError(str(exc)) from exc
            raise DownloaderError(f"Download failed: {exc}") from exc

        resolved_path = self._resolve_output_path(prepared, job_prefix, audio_only)
        if not resolved_path.is_file():
            raise DownloaderError(f"Downloaded file not found at {resolved_path}")

        filesize = resolved_path.stat().st_size
        title = str(info.get("title") or "Media")
        return resolved_path, title, filesize

    def _resolve_output_path(self, prepared: Path, job_prefix: str, audio_only: bool) -> Path:
        if audio_only:
            mp3_candidate = prepared.with_suffix(".mp3")
            if mp3_candidate.is_file():
                return mp3_candidate
        else:
            mp4_candidate = prepared.with_suffix(".mp4")
            if mp4_candidate.is_file():
                return mp4_candidate

        if prepared.is_file():
            return prepared

        matches = sorted(self.download_dir.glob(f"{job_prefix}_*"))
        if matches:
            return matches[0]
        return prepared

    def download(
        self,
        url: str,
        platform: Platform,
        quality: str = "720p",
        audio_only: bool = False,
        fallback_to_audio: bool = True,
    ) -> DownloadResult:
        """Download video or audio, falling back to audio if video exceeds size limit."""
        file_path, title, filesize = self._run_download(
            url=url,
            quality=quality,
            audio_only=audio_only,
        )

        if filesize <= self.max_size_bytes:
            return DownloadResult(
                file_path=file_path,
                title=title,
                filesize=filesize,
                is_audio=audio_only,
                platform=platform,
                fallback_to_audio=False,
            )

        remove_file_safe(file_path)

        if not audio_only and fallback_to_audio:
            audio_path, audio_title, audio_size = self._run_download(
                url=url,
                quality=quality,
                audio_only=True,
            )
            if audio_size <= self.max_size_bytes:
                return DownloadResult(
                    file_path=audio_path,
                    title=audio_title,
                    filesize=audio_size,
                    is_audio=True,
                    platform=platform,
                    fallback_to_audio=True,
                )
            remove_file_safe(audio_path)

        raise FileTooLargeError(
            f"Media exceeds maximum allowed size of {self.max_size_bytes} bytes"
        )
