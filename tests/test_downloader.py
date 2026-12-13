"""Tests for MediaDownloader wrapper with mocked yt-dlp."""

from pathlib import Path
from typing import Any

import pytest

from bot.services.downloader import (
    FileTooLargeError,
    MediaDownloader,
    MediaUnavailableError,
)
from bot.services.url_detector import Platform


class _FakeYDL:
    def __init__(self, opts: dict[str, Any], info: dict[str, Any], payload_bytes: bytes) -> None:
        self.opts = opts
        self._info = info
        self._payload_bytes = payload_bytes

    def __enter__(self) -> "_FakeYDL":
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def extract_info(self, url: str, download: bool = False) -> dict[str, Any]:
        if download:
            target = Path(self.prepare_filename(self._info))
            is_audio = "postprocessors" in self.opts
            final_path = target.with_suffix(".mp3" if is_audio else ".mp4")
            final_path.write_bytes(self._payload_bytes)
        return self._info

    def prepare_filename(self, info: dict[str, Any]) -> str:
        outtmpl = str(self.opts["outtmpl"])
        return outtmpl.replace("%(id)s", str(info["id"])).replace("%(ext)s", "mp4")


def test_get_metadata_returns_normalized_metadata(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """get_metadata should normalize title, duration, and thumbnail."""
    downloader = MediaDownloader(download_dir=tmp_path)
    info = {
        "id": "vid1",
        "title": "Sample Video",
        "duration": 42,
        "thumbnail": "https://img.example.com/1.jpg",
    }

    monkeypatch.setattr(downloader, "_create_ydl", lambda opts: _FakeYDL(opts, info, b""))

    metadata = downloader.get_metadata("https://youtu.be/vid1", Platform.YOUTUBE)
    assert metadata.title == "Sample Video"
    assert metadata.duration == 42
    assert metadata.platform == Platform.YOUTUBE


def test_download_falls_back_to_audio_when_video_exceeds_limit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Oversized video should be deleted and retried as audio when fallback_to_audio is True."""
    downloader = MediaDownloader(download_dir=tmp_path, max_size_bytes=100)
    info = {"id": "vid2", "title": "Large Video"}

    def fake_create_ydl(opts: dict[str, Any]) -> _FakeYDL:
        is_audio = "postprocessors" in opts
        payload = b"a" * (40 if is_audio else 250)
        return _FakeYDL(opts, info, payload)

    monkeypatch.setattr(downloader, "_create_ydl", fake_create_ydl)

    result = downloader.download(
        url="https://youtu.be/vid2",
        platform=Platform.YOUTUBE,
        quality="720p",
        fallback_to_audio=True,
    )

    assert result.is_audio is True
    assert result.fallback_to_audio is True
    assert result.filesize == 40
    assert result.file_path.suffix == ".mp3"
    assert list(tmp_path.glob("*.mp4")) == []


def test_download_raises_file_too_large_when_audio_also_exceeds_limit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """If both video and audio exceed limit, FileTooLargeError should be raised cleanly."""
    downloader = MediaDownloader(download_dir=tmp_path, max_size_bytes=50)
    info = {"id": "vid3", "title": "Huge Media"}

    monkeypatch.setattr(
        downloader,
        "_create_ydl",
        lambda opts: _FakeYDL(opts, info, b"x" * 200),
    )

    with pytest.raises(FileTooLargeError):
        downloader.download("https://youtu.be/vid3", Platform.YOUTUBE)

    assert list(tmp_path.iterdir()) == []


def test_get_metadata_raises_unavailable_on_private_video(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Private/deleted errors from yt-dlp should map to MediaUnavailableError."""
    downloader = MediaDownloader(download_dir=tmp_path)

    class _FailingYDL:
        def __enter__(self) -> "_FailingYDL":
            return self

        def __exit__(self, *args: object) -> None:
            return None

        def extract_info(self, url: str, download: bool = False) -> None:
            raise RuntimeError("ERROR: Video unavailable. This video is private.")

    monkeypatch.setattr(downloader, "_create_ydl", lambda opts: _FailingYDL())

    with pytest.raises(MediaUnavailableError):
        downloader.get_metadata("https://youtu.be/private", Platform.YOUTUBE)
