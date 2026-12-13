"""Temporary file management and cleanup helpers."""

import logging
import time
from pathlib import Path

logger = logging.getLogger(__name__)


def ensure_download_dir(download_dir: Path) -> Path:
    """Create the temporary download directory if it does not exist."""
    download_dir.mkdir(parents=True, exist_ok=True)
    return download_dir


def remove_file_safe(file_path: str | Path) -> bool:
    """Delete ``file_path`` if it exists without raising on missing files."""
    path = Path(file_path)
    try:
        if path.is_file():
            path.unlink()
            return True
    except OSError as exc:
        logger.warning("Failed to remove temporary file %s: %s", path, exc)
    return False


def cleanup_expired_files(download_dir: Path, max_age_seconds: int) -> int:
    """Remove files in ``download_dir`` older than ``max_age_seconds``."""
    if not download_dir.exists():
        return 0

    now = time.time()
    removed = 0
    for entry in download_dir.iterdir():
        if not entry.is_file():
            continue
        try:
            age = now - entry.stat().st_mtime
            if age > max_age_seconds:
                entry.unlink()
                removed += 1
        except OSError as exc:
            logger.warning("Failed to clean up expired file %s: %s", entry, exc)
    return removed
