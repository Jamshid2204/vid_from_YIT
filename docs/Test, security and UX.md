# Test rejasi, xavfsizlik va UX matnlari

## Test rejasi

| Test turi | Qamrov | Vosita |
| --- | --- | --- |
| Unit testlar | URL aniqlovchi, fayl hajmi hisoblash, DB CRUD funksiyalari | pytest |
| Integratsiya testlari | Downloader servis (yt-dlp/instaloader) bilan real/mock so'rovlar | pytest + responses/VCR |
| Bot handler testlari | /start, /help, link yuborish ssenariylari | aiogram test client yoki mock Update obyektlari |
| Yuklama (load) testi | Bir vaqtda ko'p foydalanuvchi so'rovi, navbat ishlashi | locust yoki qo'lda stress-test |
| Qo'lda QA | Har uch platformadan (YouTube, Instagram, TikTok) haqiqiy linklarni sinash | Jonli Telegram botda |

**Qabul qilish mezonlari (MVP uchun)**

- Uch platformaning har biridan kamida 10 ta turli link muvaffaqiyatli yuklanadi
- Noto'g'ri link yuborilganda bot tushunarli xabar qaytaradi, qotib qolmaydi
- 50MB dan katta fayllar uchun mos fallback (audio taklif yoki xabar) ishlaydi

## Xavfsizlik choralari

- **Maxfiy ma'lumotlar**: BOT\_TOKEN, DB parol va API kalitlar faqat `.env` faylida, hech qachon repozitoriyga commit qilinmaydi
- **Instagram login (agar kerak bo'lsa)**: faqat server tomonda shifrlangan holda saqlash, foydalanuvchi parolini hech qachon so'ramaslik (botning o'z texnik akkaunti orqali ishlash)
- **Rate limiting**: bir foydalanuvchidan daqiqada nechta so'rov qabul qilinishini cheklash (spam va flood'dan himoya)
- **Fayl tekshiruvi**: yuklab olingan fayl hajmi va turi tasdiqlanadi, zararli fayl yuborilmaydi
- **Vaqtinchalik fayllarni tozalash**: yuborilgan har bir fayl darhol serverdan o'chiriladi (disk to'lib qolmasligi uchun)
- **Loglash**: foydalanuvchi shaxsiy ma'lumotlari (link tarixi) faqat zarur muddat saqlanadi, ortiqcha PII yig'ilmaydi
- **Bog'liqliklarni yangilab turish**: yt-dlp va instaloader tez-tez yangilanishi kerak (platformalar o'z tuzilishini o'zgartirib turadi)

## Bot matnlari (UX copy namunalari)

| Holat | Xabar (o'zbekcha) |
| --- | --- |
| /start | "Salom! 👋 Men YouTube, Instagram va TikTok'dan video yuklab beraman. Tilni tanlang:" |
| Yuklanmoqda | "⏳ Video yuklanmoqda, biroz kuting..." |
| Muvaffaqiyatli | "✅ Mana sizning videongiz!" |
| Noto'g'ri link | "❌ Bu havolani tushunmadim. Iltimos, YouTube, Instagram yoki TikTok havolasini yuboring." |
| Video topilmadi/xususiy | "⚠️ Bu video mavjud emas yoki xususiy (private) hisobga tegishli." |
| Fayl juda katta | "📦 Video hajmi juda katta, shuning uchun faqat audio variantini yubordim." |
| Kunlik limit tugadi | "🔒 Bugungi bepul yuklab olishlar limiti tugadi. Cheklovsiz foydalanish uchun /premium ga qarang." |
| Majburiy obuna | "📢 Davom etish uchun quyidagi kanalga a'zo bo'ling: @kanal\_nomi" |
