import shared
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from pytgcalls.types import AudioPiped, AudioQuality
from utils.queue import queue_manager

current_call = {}          # chat_id -> {"song": song, "paused": bool}
current_player_message = {} # chat_id -> message_id

def get_buttons(chat_id, paused=False):
    if paused:
        btn1 = InlineKeyboardButton("▶ Resume", callback_data=f"resume|{chat_id}")
    else:
        btn1 = InlineKeyboardButton("⏸ Pause", callback_data=f"pause|{chat_id}")
    btn2 = InlineKeyboardButton("⏭ Skip", callback_data=f"skip|{chat_id}")
    btn3 = InlineKeyboardButton("⏹ Stop", callback_data=f"stop|{chat_id}")
    return InlineKeyboardMarkup([[btn1, btn2, btn3]])

def format_caption(song, position):
    return (
        f"🎵 **{song.title}**\n\n"
        f"⏱ Duration: {song.duration}s\n"
        f"👁 Views: {song.views}\n"
        f"📺 Channel: {song.channel_name}\n"
        f"🙋 Requested by: {song.requested_by}\n"
        f"🔢 Queue: #{position}"
    )

async def send_now_playing(chat_id, song, position=1, paused=False):
    bot = shared.bot
    caption = format_caption(song, position)
    try:
        msg = await bot.send_photo(
            chat_id,
            song.thumbnail,
            caption=caption,
            reply_markup=get_buttons(chat_id, paused)
        )
    except:
        msg = await bot.send_message(
            chat_id,
            caption,
            reply_markup=get_buttons(chat_id, paused)
        )
    current_player_message[chat_id] = msg.id
    return msg

async def update_now_playing(chat_id, song, position, paused=False):
    msg_id = current_player_message.get(chat_id)
    caption = format_caption(song, position)
    if not msg_id:
        return await send_now_playing(chat_id, song, position, paused)
    try:
        await shared.bot.edit_message_caption(
            chat_id, msg_id,
            caption=caption,
            reply_markup=get_buttons(chat_id, paused)
        )
    except:
        await send_now_playing(chat_id, song, position, paused)

async def delete_player(chat_id):
    msg_id = current_player_message.pop(chat_id, None)
    if msg_id:
        try:
            await shared.bot.delete_messages(chat_id, msg_id)
        except:
            pass

async def start_stream(chat_id):
    bot = shared.bot
    pytgcalls = shared.pytgcalls
    song = queue_manager.pop_next(chat_id)
    if not song:
        return
    try:
        await pytgcalls.join_group_call(
            chat_id,
            AudioPiped(song.audio_url, AudioQuality.HIGH)
        )
    except:
        # Already in call, change stream
        try:
            await pytgcalls.change_stream(
                chat_id,
                AudioPiped(song.audio_url, AudioQuality.HIGH)
            )
        except Exception as e:
            print(f"Stream join error: {e}")
            return
    current_call[chat_id] = {"song": song, "paused": False}
    await send_now_playing(chat_id, song, 1, paused=False)