from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from utils.language import get_user_lang

LANG_KEYBOARD = InlineKeyboardMarkup([
    [
        InlineKeyboardButton("🇰🇭 ខ្មែរ", callback_data="lang_km"),
        InlineKeyboardButton("🇺🇸 English", callback_data="lang_en"),
        InlineKeyboardButton("🇨🇳 中文", callback_data="lang_zh"),
    ],
    [
        InlineKeyboardButton("📢 Join Channel", url="https://t.me/+a9hI6lLp4KdjYWJl"),
    ]
])

def setup_start_handler(bot: Client):
    @bot.on_message(filters.command("start") & filters.private)
    async def start_private(_, message):
        lang = get_user_lang(message.from_user.id)
        if lang == "km":
            text = (
                "🎵 ស្វាគមន៍មកកាន់ AIDEN | Music Bot\n\n"
                "Bot សម្រាប់ចាក់ចម្រៀងក្នុង Telegram Voice Chat\n\n"
                "✅ Play YouTube Music\n"
                "✅ Voice Chat Support\n"
                "✅ Fast Streaming\n"
                "✅ Queue System\n"
                "✅ High Quality Audio\n\n"
                "សូមជ្រើសរើសភាសារបស់អ្នកខាងក្រោម"
            )
        elif lang == "zh":
            text = (
                "🎵 欢迎使用 AIDEN | 音乐机器人\n\n"
                "✅ 播放 YouTube 音乐\n✅ 语音聊天支持\n✅ 快速流媒体\n✅ 队列系统\n✅ 高质量音频\n\n请选择语言"
            )
        else:  # English
            text = (
                "🎵 Welcome to AIDEN | Music Bot\n\n"
                "Play YouTube music in Telegram Voice Chats\n\n"
                "✅ YouTube Music\n✅ Voice Chat\n✅ Fast Streaming\n✅ Queue\n✅ HD Audio\n\nSelect your language below"
            )
        await message.reply_text(text, reply_markup=LANG_KEYBOARD)

    @bot.on_message(filters.command("start") & filters.group)
    async def start_group(_, message):
        await message.reply_text("🎶 AIDEN | Music Bot is ready. Use /play to start music.")