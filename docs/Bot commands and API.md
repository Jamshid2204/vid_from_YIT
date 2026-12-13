# Bot buyruqlari va API

## Bot buyruqlari

| Buyruq | Tavsif |
| --- | --- |
| /start | Botni ishga tushirish, tilni tanlash |
| /help | Yordam va qo'llab-quvvatlanadigan platformalar ro'yxati |
| /language | Interfeys tilini o'zgartirish |
| /premium | Premium reja haqida ma'lumot va sotib olish |
| /stats (admin) | Bot statistikasi (faqat admin uchun) |
| (link yuborish) | Avtomatik video/audio yuklash jarayonini boshlaydi |

## Video yuklab olish pipeline

1. Handler linkni oladi va regex orqali platformani aniqlaydi (youtube.com/youtu.be, instagram.com, tiktok.com)
2. Link navbatga (queue) qo'yiladi, foydalanuvchiga "⏳ Yuklanmoqda..." xabari yuboriladi
3. Worker yt-dlp/instaloader yordamida metadata (sarlavha, davomiylik, mavjud formatlar) oladi
4. Fayl hajmi Telegram limitidan (standart 50MB, local Bot API server bilan 2GB) oshsa — siqish yoki faqat audio taklif qilinadi
5. Fayl yuklab olinadi va vaqtinchalik papkaga saqlanadi
6. Bot faylni foydalanuvchiga yuboradi (hajmiga qarab video/audio/document sifatida)
7. Worker vaqtinchalik faylni o'chiradi, bazadagi yozuvni "done" deb belgilaydi

## Xatoliklarni boshqarish va cheklovlar

**Xatolik holatlari**

- Noto'g'ri yoki qo'llab-quvvatlanmaydigan link → tushunarli xabar + qo'llab-quvvatlanadigan platformalar ro'yxati
- Video mavjud emas/o'chirilgan/xususiy (private) → aniq xabar
- Fayl hajmi juda katta → faqat audio taklif qilish
- Platforma API o'zgarishi (yt-dlp eskirishi) → avtomatik monitoring + yt-dlp'ni muntazam yangilab turish

**Texnik cheklovlar**

- Telegram Bot API fayl yuborish limiti: standart 50MB (local Bot API server bilan 2GB gacha)
- Instagram/TikTok rate-limiting va IP bloklanish xavfi — proxy/rotatsiya kerak bo'lishi mumkin
- Instagram private kontent uchun login talab qilinadi — xavfsizlik va ToS xatarlari yuqori
