from pyrogram import Client
from pyrogram.types import CallbackQuery
from utils.language import set_user_lang, get_user_lang, get_text
from utils.admin import is_admin
from utils.queue import queue_manager
from utils.player import current_call, update_now_playing, delete_player
from pytgcalls.types import AudioPiped, AudioQuality
import shared

async def language_callback(_, callback_query):
    lang = callback_query.data.split("_")[1]
    set_user_lang(callback_query.from_user.id, lang)
    text = get_text("language_set", lang)
    await callback_query.message.edit_text(text)
    await callback_query.answer()

async def player_callback(client, callback_query: CallbackQuery):
    data = callback_query.data.split("|")
    if len(data) != 2:
        return
    action, chat_id_str = data[0], data[1]
    chat_id = int(chat_id_str)
    user = callback_query.from_user
    chat = callback_query.message.chat

    # Admin restriction only in groups
    if chat.type in ["group", "supergroup"]:
        if not await is_admin(client, chat_id, user.id):
            await callback_query.answer(
                get_text("admin_only", "km") if chat.type != "private" else get_text("admin_only", get_user_lang(user.id)),
                show_alert=True
            )
            return

    # Private – no restrictions
    if action == "pause":
        if chat_id in current_call and not current_call[chat_id]["paused"]:
            await shared.pytgcalls.pause_stream(chat_id)
            current_call[chat_id]["paused"] = True
            await update_now_playing(
                shared.bot, chat_id, current_call[chat_id]["song"], 1, paused=True
            )
    elif action == "resume":
        if chat_id in current_call and current_call[chat_id]["paused"]:
            await shared.pytgcalls.resume_stream(chat_id)
            current_call[chat_id]["paused"] = False
            await update_now_playing(
                shared.bot, chat_id, current_call[chat_id]["song"], 1, paused=False
            )
    elif action == "skip":
        # Play next song directly
        next_song = queue_manager.pop_next(chat_id)
        if next_song:
            try:
                await shared.pytgcalls.change_stream(
                    chat_id,
                    AudioPiped(next_song.audio_url, AudioQuality.HIGH)
                )
                current_call[chat_id] = {"song": next_song, "paused": False}
                await update_now_playing(shared.bot, chat_id, next_song, 1)
            except:
                # Fallback
                await shared.pytgcalls.leave_group_call(chat_id)
                current_call.pop(chat_id, None)
                await start_stream(shared.bot, shared.pytgcalls, shared.assistant, chat_id)
        else:
            # No more songs, stop
            await shared.pytgcalls.leave_group_call(chat_id)
            current_call.pop(chat_id, None)
            await delete_player(shared.bot, chat_id)
    elif action == "stop":
        await shared.pytgcalls.leave_group_call(chat_id)
        current_call.pop(chat_id, None)
        queue_manager.clear(chat_id)
        await delete_player(shared.bot, chat_id)
    await callback_query.answer()

def setup_callback_handler(bot, pytgcalls, assistant):
    @bot.on_callback_query()
    async def dispatcher(client, callback_query):
        data = callback_query.data
        if data.startswith("lang_"):
            await language_callback(client, callback_query)
        elif "|" in data and data.split("|")[0] in ["pause", "resume", "skip", "stop"]:
            await player_callback(client, callback_query)