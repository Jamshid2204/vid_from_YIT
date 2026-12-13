# tasks.md

MVP uchun vazifalar ro'yxati — vibe-coding agenti (yoki dasturchi) bosqichma-bosqich belgilab boradi.

## 1-bosqich — Poydevor

- [x] Repozitoriya va papka tuzilishini yaratish ("Texnik arxitektura" bo'limidagi sxema bo'yicha)
- [x] `.env.example`, `requirements.txt`, `docker-compose.yml`, `Dockerfile` tayyorlash
- [x] PostgreSQL ulanishi va `users`, `downloads` jadvallarini yaratish (models + migratsiya)
- [x] aiogram bot skeletonini yaratish, `/start` va `/help` handlerlari

## 2-bosqich — Asosiy yuklab olish funksiyasi

- [x] URL aniqlovchi (`url_detector.py`) — YouTube/TikTok/Instagram linklarini regex bilan ajratish
- [x] yt-dlp wrapper (`downloader.py`) — metadata olish va yuklab olish funksiyasi
- [x] Celery worker sozlash, yuklab olish vazifasini navbatga qo'yish
- [x] Faylni foydalanuvchiga yuborish va vaqtinchalik faylni tozalash logikasi
- [x] Fayl hajmi limiti (50MB) uchun fallback (audio taklif qilish)

## 3-bosqich — UX va ko'p tillilik

- [x] Til tanlash (`/language`) va uz/ru/en matnlarni joylashtirish (i18n)
- [x] Xatolik holatlari uchun tushunarli xabarlar ("Bot matnlari" bo'limidagi namunalar asosida)
- [x] Inline tugmalar bilan sifat/format tanlash

## 4-bosqich — Monetizatsiya

- [ ] Majburiy kanalga a'zolik tekshiruvi
- [ ] `subscriptions` jadvali va Premium reja logikasi
- [ ] Click/Payme to'lov integratsiyasi
- [x] Kunlik limit hisoblagichi (bepul foydalanuvchilar uchun)

## 5-bosqich — Sifat va ishga tushirish

- [ ] Unit va integratsiya testlarini yozish ("Test rejasi" bo'limi bo'yicha)
- [ ] Sentry monitoring ulash
- [ ] VPS'ga Docker Compose orqali deploy qilish
- [ ] Har uch platformadan kamida 10 tadan link bilan qo'lda QA testdan o'tkazish
