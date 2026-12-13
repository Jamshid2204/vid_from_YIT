"""Localization strings for Uzbek (uz), Russian (ru), and English (en)."""

from typing import Final

SUPPORTED_LANGUAGES: Final[tuple[str, ...]] = ("uz", "ru", "en")
DEFAULT_LANGUAGE: Final[str] = "uz"

LANGUAGE_LABELS: Final[dict[str, str]] = {
    "uz": "🇺🇿 O'zbekcha",
    "ru": "🇷🇺 Русский",
    "en": "🇬🇧 English",
}

MESSAGES: Final[dict[str, dict[str, str]]] = {
    "uz": {
        "start": (
            "Salom! 👋 Men YouTube, Instagram va TikTok'dan video yuklab beraman. "
            "Tilni tanlang:"
        ),
        "welcome_ready": (
            "Ajoyib! Endi menga YouTube, Instagram yoki TikTok havolasini yuboring — "
            "men uni yuklab beraman."
        ),
        "help": (
            "📖 <b>Yordam</b>\n\n"
            "Qo'llab-quvvatlanadigan platformalar:\n"
            "• YouTube (video, Shorts)\n"
            "• Instagram (Post, Reels)\n"
            "• TikTok (watermarksiz video)\n\n"
            "Buyruqlar:\n"
            "/start — Botni qayta ishga tushirish\n"
            "/help — Yordam\n"
            "/language — Interfeys tilini o'zgartirish\n"
            "/premium — Premium reja haqida ma'lumot"
        ),
        "choose_language": "🌐 Interfeys tilini tanlang:",
        "language_updated": "✅ Til o'zbek tiliga o'zgartirildi.",
        "choose_quality": "🎬 Yuklab olish formatini tanlang:",
        "downloading": "⏳ Video yuklanmoqda, biroz kuting...",
        "media_caption": "🤖 {bot_name}\n🔗 {url}",
        "success": "✅ Mana sizning videongiz!",
        "success_audio": "✅ Mana sizning audiongiz!",
        "invalid_link": (
            "❌ Bu havolani tushunmadim. Iltimos, YouTube, Instagram yoki TikTok "
            "havolasini yuboring."
        ),
        "not_found_or_private": (
            "⚠️ Bu video mavjud emas yoki xususiy (private) hisobga tegishli."
        ),
        "file_too_large": (
            "📦 Video hajmi juda katta, shuning uchun faqat audio variantini yubordim."
        ),
        "file_too_large_error": (
            "📦 Kechirasiz, fayl hajmi Telegram limiti (50 MB) dan katta bo'lgani uchun "
            "uni yuborib bo'lmadi."
        ),
        "daily_limit_reached": (
            "🔒 Bugungi bepul yuklab olishlar limiti tugadi. "
            "Cheklovsiz foydalanish uchun /premium ga qarang."
        ),
        "subscription_required": (
            "📢 Davom etish uchun quyidagi kanalga a'zo bo'ling: {channel}"
        ),
        "download_failed": (
            "❌ Yuklab olishda xatolik yuz berdi. Iltimos, birozdan so'ng qayta urinib ko'ring."
        ),
        "premium_info": (
            "⭐️ <b>Premium reja</b>\n\n"
            "• Cheklovsiz kunlik yuklab olish\n"
            "• Yuqori sifat (1080p+)\n"
            "• Tezkor navbat va reklamasiz foydalanish\n\n"
            "Tez orada ishga tushiriladi!"
        ),
        "admin_only": "⛔️ Bu buyruq faqat administratorlar uchun.",
        "stats_template": (
            "📊 <b>Bot statistikasi</b>\n\n"
            "👥 Foydalanuvchilar: {users_count}\n"
            "📥 Jami yuklamalar: {total_downloads}\n"
            "✅ Muvaffaqiyatli: {done_downloads}\n"
            "❌ Xatoliklar: {error_downloads}"
        ),
        "btn_audio": "🎵 Audio (MP3)",
    },
    "ru": {
        "start": (
            "Привет! 👋 Я помогаю скачивать видео с YouTube, Instagram и TikTok. "
            "Выберите язык:"
        ),
        "welcome_ready": (
            "Отлично! Просто отправьте мне ссылку на YouTube, Instagram или TikTok — "
            "и я скачаю файл."
        ),
        "help": (
            "📖 <b>Помощь</b>\n\n"
            "Поддерживаемые платформы:\n"
            "• YouTube (видео, Shorts)\n"
            "• Instagram (Post, Reels)\n"
            "• TikTok (видео без водяного знака)\n\n"
            "Команды:\n"
            "/start — Перезапустить бота\n"
            "/help — Помощь\n"
            "/language — Сменить язык интерфейса\n"
            "/premium — Информация о Premium"
        ),
        "choose_language": "🌐 Выберите язык интерфейса:",
        "language_updated": "✅ Язык изменён на русский.",
        "choose_quality": "🎬 Выберите формат загрузки:",
        "downloading": "⏳ Видео загружается, пожалуйста подождите...",
        "media_caption": "🤖 {bot_name}\n🔗 {url}",
        "success": "✅ Вот ваше видео!",
        "success_audio": "✅ Вот ваше аудио!",
        "invalid_link": (
            "❌ Не удалось распознать ссылку. Пожалуйста, отправьте ссылку на "
            "YouTube, Instagram или TikTok."
        ),
        "not_found_or_private": (
            "⚠️ Это видео недоступно или принадлежит приватному аккаунту."
        ),
        "file_too_large": (
            "📦 Размер видео слишком большой, поэтому я отправил только аудио."
        ),
        "file_too_large_error": (
            "📦 Извините, файл превышает лимит Telegram (50 МБ) и не может быть отправлен."
        ),
        "daily_limit_reached": (
            "🔒 Дневной лимит бесплатных загрузок исчерпан. "
            "Для безлимитного доступа смотрите /premium."
        ),
        "subscription_required": (
            "📢 Для продолжения подпишитесь на канал: {channel}"
        ),
        "download_failed": (
            "❌ Произошла ошибка при загрузке. Пожалуйста, попробуйте позже."
        ),
        "premium_info": (
            "⭐️ <b>Premium-подписка</b>\n\n"
            "• Безлимитные загрузки в день\n"
            "• Высокое качество (1080p+)\n"
            "• Приоритетная очередь и без рекламы\n\n"
            "Скоро будет доступно!"
        ),
        "admin_only": "⛔️ Эта команда доступна только администраторам.",
        "stats_template": (
            "📊 <b>Статистика бота</b>\n\n"
            "👥 Пользователи: {users_count}\n"
            "📥 Всего загрузок: {total_downloads}\n"
            "✅ Успешных: {done_downloads}\n"
            "❌ Ошибок: {error_downloads}"
        ),
        "btn_audio": "🎵 Аудио (MP3)",
    },
    "en": {
        "start": (
            "Hi! 👋 I can download videos from YouTube, Instagram, and TikTok. "
            "Choose your language:"
        ),
        "welcome_ready": (
            "Great! Just send me a YouTube, Instagram, or TikTok link and I will "
            "download it for you."
        ),
        "help": (
            "📖 <b>Help</b>\n\n"
            "Supported platforms:\n"
            "• YouTube (videos, Shorts)\n"
            "• Instagram (Posts, Reels)\n"
            "• TikTok (no-watermark videos)\n\n"
            "Commands:\n"
            "/start — Restart the bot\n"
            "/help — Help\n"
            "/language — Change interface language\n"
            "/premium — Premium plan info"
        ),
        "choose_language": "🌐 Choose your interface language:",
        "language_updated": "✅ Language updated to English.",
        "choose_quality": "🎬 Select download format:",
        "downloading": "⏳ Downloading video, please wait...",
        "media_caption": "🤖 {bot_name}\n🔗 {url}",
        "success": "✅ Here is your video!",
        "success_audio": "✅ Here is your audio!",
        "invalid_link": (
            "❌ I couldn't recognize that link. Please send a YouTube, Instagram, "
            "or TikTok URL."
        ),
        "not_found_or_private": (
            "⚠️ This video is unavailable or belongs to a private account."
        ),
        "file_too_large": (
            "📦 The video file was too large, so I sent the audio version instead."
        ),
        "file_too_large_error": (
            "📦 Sorry, the file exceeds Telegram's 50 MB limit and could not be sent."
        ),
        "daily_limit_reached": (
            "🔒 You have reached today's free download limit. "
            "Check /premium for unlimited downloads."
        ),
        "subscription_required": (
            "📢 Please subscribe to the following channel to continue: {channel}"
        ),
        "download_failed": (
            "❌ An error occurred while downloading. Please try again later."
        ),
        "premium_info": (
            "⭐️ <b>Premium Plan</b>\n\n"
            "• Unlimited daily downloads\n"
            "• High quality (1080p+)\n"
            "• Priority queue and ad-free experience\n\n"
            "Coming soon!"
        ),
        "admin_only": "⛔️ This command is for administrators only.",
        "stats_template": (
            "📊 <b>Bot Statistics</b>\n\n"
            "👥 Users: {users_count}\n"
            "📥 Total downloads: {total_downloads}\n"
            "✅ Completed: {done_downloads}\n"
            "❌ Failed: {error_downloads}"
        ),
        "btn_audio": "🎵 Audio (MP3)",
    },
}


def get_text(key: str, lang: str = DEFAULT_LANGUAGE, **kwargs: object) -> str:
    """Return localized string for ``key`` in ``lang``, falling back to default language."""
    normalized_lang = lang if lang in MESSAGES else DEFAULT_LANGUAGE
    template = MESSAGES[normalized_lang].get(key) or MESSAGES[DEFAULT_LANGUAGE][key]
    return template.format(**kwargs) if kwargs else template


def format_media_caption(
    bot_name: str,
    url: str,
    lang: str = DEFAULT_LANGUAGE,
    fallback_to_audio: bool = False,
) -> str:
    """Build caption showing the bot name and original video link."""
    caption = get_text("media_caption", lang, bot_name=bot_name, url=url)
    if fallback_to_audio:
        caption = f"{get_text('file_too_large', lang)}\n\n{caption}"
    return caption[:1024]
