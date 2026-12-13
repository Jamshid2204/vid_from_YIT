# Deploy, monetizatsiya va reja

## Monetizatsiya strategiyasi

- **Bepul reja**: kuniga cheklangan yuklab olishlar soni (masalan, 10 ta/kun), oddiy sifat
- **Majburiy obuna reklamasi**: foydalanishdan oldin sponsor kanalga a'zo bo'lish talabi
- **Premium reja** (oylik to'lov): cheklovsiz yuklab olish, tezkor navbat, yuqori sifat (1080p+), watermarksiz
- **To'lov tizimi**: Payme/Click (O'zbekiston uchun) yoki Telegram Stars/Payments API

## Deploy va infratuzilma

- **Dastlabki bosqich**: VPS (Hetzner, DigitalOcean yoki mahalliy provayder) + Docker Compose
- **CI/CD**: GitHub Actions orqali avtomatik test va deploy
- **Muhit o'zgaruvchilari**: BOT\_TOKEN, DATABASE\_URL, REDIS\_URL, SENTRY\_DSN (.env fayl orqali)
- **Monitoring**: Sentry (xatoliklar), UptimeRobot (uptime kuzatuvi)
- **Backup**: ma'lumotlar bazasining kunlik avtomatik backup'i

## Huquqiy xatarlar

- YouTube/Instagram/TikTok ToS video yuklab olishni cheklaydi — bot shaxsiy foydalanish uchunligini ta'kidlash tavsiya etiladi
- Mualliflik huquqi bilan himoyalangan kontentni qayta tarqatishdan saqlanish
- Platformalar botlarni bloklashi mumkin — zaxira (fallback) usullarni rejalashtirish kerak

## Yo'l xaritasi

1. **1-bosqich (2 hafta)** — MVP: YouTube + TikTok yuklash, asosiy handlerlar, ma'lumotlar bazasi
2. **2-bosqich (1 hafta)** — Instagram qo'llab-quvvatlash, til tanlash, xatoliklarni boshqarish
3. **3-bosqich (1 hafta)** — Majburiy obuna reklamasi, statistika
4. **4-bosqich (2 hafta)** — Premium reja, to'lov integratsiyasi, admin panel
5. **5-bosqich** — Monitoring, optimallashtirish, scale qilish
