YouTube/Instagram/TikTok Video Yuklab Oluvchi Bot — Loyiha Hujjatlari

Dec 12, 2026 · @Jamshid Jumaboyev

Ushbu loyiha — Telegram orqali YouTube, Instagram va TikTok havolalaridan video/audio yuklab beruvchi bot bo'lib, quyida uni vibe-coding usulida ishlab chiqish uchun kerakli barcha hujjatlar (mahsulot talablari, arxitektura, API va reja) jamlangan.

Muammo va yechim

- Muammo: foydalanuvchilar YouTube, Instagram va TikTok'dagi videolarni tezkor va watermarksiz yuklab olishni xohlaydi, lekin mavjud xizmatlarning ko'pi reklama bilan to'lib ketgan yoki ishonchsiz.
- Yechim: Telegram bot — foydalanuvchi shunchaki video havolasini yuboradi, bot esa faylni to'g'ridan-to'g'ri qaytaradi, qo'shimcha sayt yoki ilova talab qilinmaydi.

Maqsadli auditoriya

- Ijtimoiy tarmoqlardan tez-tez video saqlaydigan oddiy foydalanuvchilar
- Referens/kontent yig'uvchi kontent yaratuvchilar
- O'zbek va rus tilida so'zlashuvchi (O'zbekiston, MDH) foydalanuvchilar

Funksional talablar

| Funksiya | Tavsif | Bosqich |
| YouTube'dan video yuklash | Link yuborilganda video/audio formatda qaytarish | MVP |
| TikTok'dan video yuklash | Watermarksiz video | MVP |
| Instagram'dan yuklash (public) | Post, Reels | MVP |
| Instagram'dan yuklash (private/story) | Login talab qiladi | V2 |
| Format va sifat tanlash | 720p/1080p video, mp3 audio | MVP |
| Fayl hajmi cheklovi va siqish | Telegram limitiga moslashtirish | MVP |
| Ko'p tillilik (uz/ru/en) | Interfeys tilini tanlash | MVP |
| Majburiy kanalga a'zolik (reklama) | Bepul foydalanishdan oldin sponsor kanal | V1.5 |
| Premium obuna | Reklamasiz, tezkor navbat, yuqori sifat | V2 |
| Admin panel va statistika | Foydalanuvchi va yuklab olish statistikasi | V2 |

Foydalanuvchi oqimi

1. Foydalanuvchi /start yuboradi → til tanlaydi, qisqa yo'riqnoma oladi
2. Foydalanuvchi video havolasini yuboradi (YouTube/Instagram/TikTok)
3. Bot platformani aniqlaydi va "⏳ Yuklanmoqda..." xabarini ko'rsatadi
4. Bot videoni serverga yuklab oladi va mavjud formatlarni aniqlaydi
5. Bir nechta sifat mavjud bo'lsa — inline tugmalar bilan tanlov beriladi
6. Foydalanuvchi sifat/formatni tanlaydi (yoki standart format avtomatik yuboriladi)
7. Bot faylni Telegram orqali yuboradi va vaqtinchalik faylni serverdan o'chiradi

MVP doirasi

Kiradi: YouTube, TikTok, Instagram (public postlar)dan video/audio yuklash; uz/ru/en til; asosiy xatolik xabarlari.

Kirmaydi (V2 uchun qoldiriladi): Instagram private/story, playlist/kanal yuklash, to'lov integratsiyasi, admin panel.
