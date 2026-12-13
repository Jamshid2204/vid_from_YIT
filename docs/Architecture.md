# Texnik arxitektura

## Tech stack

| Qatlam | Texnologiya | Izoh |
| --- | --- | --- |
| Bot framework | aiogram (Python, async) | python-telegram-bot ham mos, aiogram tezroq |
| Video yuklash | yt-dlp | YouTube, TikTok va 1000+ saytni qo'llab-quvvatlaydi |
| Instagram uchun | instaloader yoki yt-dlp | Public postlar uchun yetarli |
| Backend tili | Python 3.11+ |  |
| Navbat/worker | Celery + Redis | Yuklamani navbatga qo'yish, parallel ishlash |
| Ma'lumotlar bazasi | PostgreSQL | Foydalanuvchi, obuna, statistika |
| Fayl saqlash | Lokal disk + avtomatik tozalash | Doimiy saqlash shart emas |
| Konteynerizatsiya | Docker + docker-compose | Deploy uchun |
| Monitoring | Sentry, UptimeRobot | Xatolik va uptime kuzatuvi |

## Tizim arxitekturasi

```
[Telegram foydalanuvchisi]
        |  link yuboradi
        v
[Telegram Bot API] --webhook/polling--> [Bot Server (aiogram)]
                                            |
                           +----------------+-----------------+
                           v                v                 v
                   [URL aniqlovchi]   [Navbat (Redis)]   [Ma'lumotlar bazasi]
                           |                |
                           v                v
                     [Downloader] -----> [Worker (Celery)]
                     (yt-dlp, instaloader)
                           |
                           v
                 [Vaqtinchalik fayl papkasi]
                           |
                           v
                [Telegram orqali foydalanuvchiga yuborish]
                           |
                           v
                  [Faylni o'chirish (cleanup)]
```

## Ma'lumotlar bazasi sxemasi

| Jadval | Ustunlar |
| --- | --- |
| users | id, telegram\_id, username, til, is\_premium, created\_at |
| downloads | id, user\_id, url, platforma, holat (pending/done/error), fayl\_hajmi, yaratilgan\_vaqt |
| subscriptions | id, user\_id, reja, boshlangan\_vaqt, tugash\_vaqti |
| statistics (ixtiyoriy) | kun, yuklab\_olishlar\_soni, yangi\_foydalanuvchilar |

## Papka tuzilishi

```
video-downloader-bot/
|-- bot/
|   |-- __init__.py
|   |-- main.py              # Bot ishga tushirish nuqtasi
|   |-- handlers/
|   |   |-- start.py
|   |   |-- download.py
|   |   `-- settings.py
|   |-- services/
|   |   |-- downloader.py    # yt-dlp/instaloader wrapper
|   |   |-- url_detector.py  # platforma aniqlash
|   |   `-- file_cleaner.py
|   |-- db/
|   |   |-- models.py
|   |   `-- crud.py
|   `-- config.py
|-- worker/
|   `-- tasks.py             # Celery tasklar
|-- tests/
|-- .env.example
|-- docker-compose.yml
|-- Dockerfile
|-- requirements.txt
`-- README.md
```
