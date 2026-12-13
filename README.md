# Video Downloader Telegram Bot

Telegram bot for downloading videos and audio from **YouTube**, **Instagram** (public posts/Reels), and **TikTok** (without watermark), built with `aiogram`, `yt-dlp`, `Celery + Redis`, and `PostgreSQL`.

## Project Structure

```
bot/
  config.py          # Environment settings (pydantic-settings)
  i18n.py            # Localization (uz, ru, en)
  keyboards.py       # Inline keyboards
  main.py            # Bot entrypoint
  db/
    models.py        # User, Download, Subscription ORM models
    session.py       # Async & sync SQLAlchemy engines/sessions
    crud.py          # Async DB operations
  handlers/
    start.py         # /start, /help, /stats
    settings.py      # /language, /premium
    download.py      # URL detection & quality selection
  services/
    url_detector.py  # Regex platform & URL detection
    downloader.py    # yt-dlp wrapper with 50MB audio fallback
    file_cleaner.py  # Temp file cleanup helpers
worker/
  tasks.py           # Celery tasks for download, delivery & cleanup
alembic/             # Database migrations
tests/               # Unit and handler tests
```

## Quick Start (Docker Compose)

1. Copy `.env.example` to `.env` and fill in `BOT_TOKEN`:
   ```bash
   cp .env.example .env
   ```
2. Start all services (`db`, `redis`, `bot`, `worker`):
   ```bash
   docker-compose up --build
   ```

## Local Development

1. Install dependencies:
   ```bash
   pip install -r requirements-dev.txt
   ```
2. Run migrations:
   ```bash
   python -m alembic upgrade head
   ```
3. Run tests and linters:
   ```bash
   pytest
   black .
   ruff check --fix .
   ```
