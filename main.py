import asyncio
from pyrogram import Client, idle
from pytgcalls import PyTgCalls
from config import API_ID, API_HASH, BOT_TOKEN, ASSISTANT_SESSION
import shared
from utils.queue import queue_manager
from utils.player import current_call, update_now_playing, delete_player
from pytgcalls.types import AudioPiped, AudioQuality

# ========== CLIENTS ==========
assistant = Client(
    "assistant",
    api_id=API_ID,
    api_hash=API_HASH,
    session_string=ASSISTANT_SESSION,
)

bot = Client(
    "bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
)

pytgcalls = PyTgCalls(assistant)

# Store references globally
shared.bot = bot
shared.pytgcalls = pytgcalls
shared.assistant = assistant

# ========== HANDLERS ==========
from plugins.start import setup_start_handler
from plugins.play import setup_play_handler
from plugins.callbacks import setup_callback_handler

setup_start_handler(bot)
setup_play_handler(bot, pytgcalls, assistant)
setup_callback_handler(bot, pytgcalls, assistant)

# ========== STREAM END EVENT ==========
@pytgcalls.on_stream_end()
async def stream_end(_, update):
    chat_id = update.chat_id
    if chat_id in current_call:
        del current_call[chat_id]
    next_song = queue_manager.pop_next(chat_id)
    if next_song:
        try:
            await pytgcalls.change_stream(
                chat_id,
                AudioPiped(next_song.audio_url, AudioQuality.HIGH)
            )
            current_call[chat_id] = {"song": next_song, "paused": False}
            await update_now_playing(bot, chat_id, next_song, 1)
        except:
            pass
    else:
        try:
            await pytgcalls.leave_group_call(chat_id)
        except:
            pass
        await delete_player(bot, chat_id)

# ========== START ==========
async def main():
    await bot.start()
    await assistant.start()
    await pytgcalls.start()
    print("🎵 AIDEN | Music Bot is running...")
    await idle()

if __name__ == "__main__":
    asyncio.run(main())