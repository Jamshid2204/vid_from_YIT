"""Tests for temporary file management and cleanup helpers."""

import os
import time
from pathlib import Path

from bot.services.file_cleaner import (
    cleanup_expired_files,
    ensure_download_dir,
    remove_file_safe,
)


def test_ensure_download_dir_creates_directory(tmp_path: Path) -> None:
    """ensure_download_dir should create nested directories if missing."""
    target = tmp_path / "nested" / "downloads"
    created = ensure_download_dir(target)
    assert created == target
    assert target.is_dir()


def test_remove_file_safe_handles_existing_and_missing(tmp_path: Path) -> None:
    """remove_file_safe should delete existing files and return False on missing ones."""
    sample = tmp_path / "video.mp4"
    sample.write_bytes(b"data")

    assert remove_file_safe(sample) is True
    assert not sample.exists()
    assert remove_file_safe(sample) is False


def test_cleanup_expired_files_deletes_only_old_files(tmp_path: Path) -> None:
    """cleanup_expired_files should remove expired files and keep fresh files."""
    old_file = tmp_path / "old.mp4"
    fresh_file = tmp_path / "fresh.mp4"
    old_file.write_bytes(b"old")
    fresh_file.write_bytes(b"fresh")

    old_mtime = time.time() - 7200
    os.utime(old_file, (old_mtime, old_mtime))

    removed_count = cleanup_expired_files(tmp_path, max_age_seconds=3600)

    assert removed_count == 1
    assert not old_file.exists()
    assert fresh_file.exists()
