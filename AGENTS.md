# AGENTS.md

AI kodlash agenti (Claude Code va shunga o'xshash vositalar) uchun loyiha konteksti va qoidalari. Vibe-coding paytida bu fayl agentga "xotira" va cheklov beradi.

## Loyiha haqida

Telegram bot: YouTube, Instagram, TikTok havolalaridan video/audio yuklab beradi. Tilni Python 3.11+, aiogram, yt-dlp, PostgreSQL, Celery+Redis. To'liq tafsilotlar — shu hujjatning "Texnik arxitektura" va "Bot buyruqlari va API" bo'limlarida.

## Kodlash konventsiyalari

- Python: PEP8, `black` formatlovchi, `ruff` linter
- Barcha funksiya va metodlarda type hints ishlatiladi
- aiogram handlerlari async/await uslubida yoziladi, bloklovchi (sync) chaqiruvlar handler ichida bo'lmasligi kerak — ular `worker/tasks.py`ga (Celery) chiqariladi
- Fayl/papka nomlash: snake\_case (`url_detector.py`), sinflar PascalCase, konstantalar UPPER\_CASE
- Har bir yangi servis/modul uchun mos `tests/` papkasida test yoziladi

## Buyruqlar

- Testlarni ishga tushirish: `pytest`
- Formatlash: `black .` va `ruff check --fix .`
- Lokal ishga tushirish: `docker-compose up --build`
- Migratsiyalar: `alembic upgrade head` (agar Alembic ishlatilsa)

## Muhim cheklovlar (agent bilishi shart)

- Telegram fayl yuborish limiti: standart 50MB — undan katta fayllarda fallback kerak
- `.env` fayldagi maxfiy ma'lumotlar (BOT\_TOKEN va h.k.) hech qachon kodga yoki commitga yozilmaydi
- yt-dlp/instaloader tez-tez yangilanishi kerak bo'lgan tashqi kutubxonalar — ularning API'siga qattiq bog'lanib qolmaslik kerak
- Platformalar ToS'ini buzadigan funksiyalar (masalan, ommaviy/avtomatlashtirilgan scraping) qo'shishdan saqlanish
