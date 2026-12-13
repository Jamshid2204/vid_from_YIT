"""Celery tasks for asynchronous media downloading and Telegram delivery."""

import asyncio
import logging
from pathlib import Path

from aiogram import Bot
from aiogram.types import FSInputFile
from celery import Celery

from bot.config import get_settings
from bot.db.models import Download, DownloadStatus
from bot.db.session import get_sync_session_factory
from bot.i18n import format_media_caption, get_text
from bot.services.downloader import (
    DownloaderError,
    FileTooLargeError,
    MediaDownloader,
    MediaUnavailableError,
)
from bot.services.file_cleaner import cleanup_expired_files, remove_file_safe
from bot.services.url_detector import Platform

logger = logging.getLogger(__name__)
settings = get_settings()

celery_app = Celery(
    "video_downloader",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
)
celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    task_track_started=True,
    worker_prefetch_multiplier=1,
)


def _update_download_record(download_id: int, status: str, file_size: int | None = None) -> None:
    session_factory = get_sync_session_factory()
    with session_factory() as session:
        record = session.get(Download, download_id)
        if record is None:
            return
        record.status = status
        if file_size is not None:
            record.file_size = file_size
        session.commit()


def _format_bot_display_name(first_name: str | None, username: str | None) -> str:
    if first_name and username:
        if first_name.casefold() == username.casefold():
            return f"@{username}"
        return f"{first_name} (@{username})"
    if username:
        return f"@{username}"
    return first_name or "Bot"


async def _send_media_to_telegram(
    chat_id: int,
    status_message_id: int,
    file_path: Path,
    title: str,
    url: str,
    is_audio: bool,
    fallback_to_audio: bool,
    lang: str,
) -> None:
    bot = Bot(token=settings.BOT_TOKEN)
    try:
        me = await bot.get_me()
        bot_name = _format_bot_display_name(me.first_name, me.username)
        caption = format_media_caption(
            bot_name=bot_name,
            url=url,
            lang=lang,
            fallback_to_audio=fallback_to_audio,
        )
        media_file = FSInputFile(path=file_path, filename=file_path.name)
        if is_audio:
            await bot.send_audio(chat_id=chat_id, audio=media_file, title=title, caption=caption)
        else:
            await bot.send_video(
                chat_id=chat_id,
                video=media_file,
                caption=caption,
                supports_streaming=True,
            )
        await bot.delete_message(chat_id=chat_id, message_id=status_message_id)
    finally:
        await bot.session.close()


async def _send_error_to_telegram(
    chat_id: int,
    status_message_id: int,
    text: str,
) -> None:
    bot = Bot(token=settings.BOT_TOKEN)
    try:
        await bot.edit_message_text(chat_id=chat_id, message_id=status_message_id, text=text)
    finally:
        await bot.session.close()


@celery_app.task(name="worker.tasks.process_video_download", bind=True, max_retries=2)
def process_video_download(
    self: object,
    download_id: int,
    chat_id: int,
    status_message_id: int,
    url: str,
    platform_value: str,
    quality: str = "720p",
    audio_only: bool = False,
    lang: str = "uz",
) -> dict[str, object]:
    """Download media, send it to the Telegram user, update DB, and remove temp files."""
    platform = Platform(platform_value)
    downloader = MediaDownloader(
        download_dir=settings.DOWNLOAD_DIR,
        max_size_bytes=settings.max_telegram_file_size_bytes,
    )
    downloaded_path: Path | None = None

    try:
        result = downloader.download(
            url=url,
            platform=platform,
            quality=quality,
            audio_only=audio_only,
            fallback_to_audio=True,
        )
        downloaded_path = result.file_path

        asyncio.run(
            _send_media_to_telegram(
                chat_id=chat_id,
                status_message_id=status_message_id,
                file_path=result.file_path,
                title=result.title,
                url=url,
                is_audio=result.is_audio,
                fallback_to_audio=result.fallback_to_audio,
                lang=lang,
            )
        )
        _update_download_record(
            download_id=download_id,
            status=DownloadStatus.DONE,
            file_size=result.filesize,
        )
        return {"status": DownloadStatus.DONE, "file_size": result.filesize}

    except MediaUnavailableError as exc:
        logger.warning("Media unavailable for download %s: %s", download_id, exc)
        _update_download_record(download_id=download_id, status=DownloadStatus.ERROR)
        asyncio.run(
            _send_error_to_telegram(
                chat_id=chat_id,
                status_message_id=status_message_id,
                text=get_text("not_found_or_private", lang),
            )
        )
        return {"status": DownloadStatus.ERROR, "reason": "unavailable"}

    except FileTooLargeError as exc:
        logger.warning("Media too large for download %s: %s", download_id, exc)
        _update_download_record(download_id=download_id, status=DownloadStatus.ERROR)
        asyncio.run(
            _send_error_to_telegram(
                chat_id=chat_id,
                status_message_id=status_message_id,
                text=get_text("file_too_large_error", lang),
            )
        )
        return {"status": DownloadStatus.ERROR, "reason": "file_too_large"}

    except DownloaderError as exc:
        logger.exception("Download failed for download %s: %s", download_id, exc)
        _update_download_record(download_id=download_id, status=DownloadStatus.ERROR)
        asyncio.run(
            _send_error_to_telegram(
                chat_id=chat_id,
                status_message_id=status_message_id,
                text=get_text("download_failed", lang),
            )
        )
        return {"status": DownloadStatus.ERROR, "reason": "downloader_error"}

    finally:
        if downloaded_path is not None:
            remove_file_safe(downloaded_path)


@celery_app.task(name="worker.tasks.cleanup_temp_files")
def cleanup_temp_files() -> int:
    """Periodic cleanup task for stale files in the temporary download directory."""
    return cleanup_expired_files(
        download_dir=settings.DOWNLOAD_DIR,
        max_age_seconds=settings.CLEANUP_MAX_AGE_SECONDS,
    )
