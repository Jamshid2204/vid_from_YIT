# decisions.md

Arxitektura qarorlari jurnali (ADR). Har bir muhim texnik tanlov va uning sababi shu yerda qayd etiladi — agent yoki yangi dasturchi "nega aynan shunday qilingan" degan savolga javob topadi.

| # | Qaror | Sabab | Ko'rib chiqilgan muqobillar |
| --- | --- | --- | --- |
| 1 | Bot framework: **aiogram** | Async, yuqori tezlik, faol community, FSM qo'llab-quvvatlashi yaxshi | python-telegram-bot (sinxron API, biroz og'irroq) |
| 2 | Video yuklash: **yt-dlp** | Eng ko'p platformani (shu jumladan YouTube, TikTok) qo'llab-quvvatlaydi, faol rivojlanmoqda | youtube-dl (rivojlanishi sekinlashgan) |
| 3 | Instagram uchun: **yt-dlp + instaloader fallback** | yt-dlp ko'p holatda yetarli, instaloader murakkabroq (login talab qiladigan) holatlar uchun | Faqat instaloader (sozlash murakkabroq) |
| 4 | Ma'lumotlar bazasi: **PostgreSQL** | Kelajakda scale qilish, murakkab so'rovlar va subscription mantig'i uchun mos | SQLite (faqat MVP uchun yetarli, lekin o'sishga mos emas) |
| 5 | Navbat/worker: **Celery + Redis** | Yuklab olish vazifalarini bot jarayonidan ajratish, retry va scaling imkoniyati | asyncio.Queue (oddiyroq, lekin bir nechta serverga scale qilib bo'lmaydi) |
| 6 | To'lov: **Click/Payme** | O'zbekiston bozorida eng ko'p tarqalgan to'lov usullari | Telegram Stars (xalqaro, lekin mahalliy foydalanuvchi uchun noodatiy) |
| 7 | Deploy: **Docker Compose + VPS** | Oddiy, arzon, to'liq nazorat | Managed PaaS (Railway/Render) — tezroq, lekin narx va cheklovlar MVP uchun ortiqcha |

*Yangi muhim qaror qabul qilinganda shu jadvalga qator qo'shiladi: sana, qaror, sabab va ko'rib chiqilgan muqobillar bilan.*
