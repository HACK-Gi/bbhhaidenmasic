from pyrogram import Client, filters
from utils.youtube import search_and_extract
from utils.queue import queue_manager, Song
from utils.player import start_stream

def setup_play_handler(bot, pytgcalls, assistant):
    @bot.on_message(filters.command("play") & (filters.group | filters.private))
    async def play_cmd(_, message):
        if len(message.command) < 2:
            await message.reply_text("Usage: /play <song name or YouTube URL>")
            return
        query = message.text.split(maxsplit=1)[1]
        chat_id = message.chat.id
        user_mention = message.from_user.mention

        info, error = await search_and_extract(query)
        if error:
            await message.reply_text(f"❌ Error: {error}")
            return

        audio_url = info.get("url")
        if not audio_url:
            await message.reply_text("❌ Could not extract audio stream.")
            return

        song = Song(info, requested_by=user_mention)
        song.audio_url = audio_url
        queue_manager.add(chat_id, song)
        queue_size = len(queue_manager.get_queue(chat_id))

        from utils.player import current_call
        if chat_id not in current_call or current_call[chat_id] is None:
            await start_stream(bot, pytgcalls, assistant, chat_id)
        else:
            await message.reply_text(f"✅ Added to queue at position #{queue_size}")