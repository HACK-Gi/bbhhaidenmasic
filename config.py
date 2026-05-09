import os

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
ASSISTANT_SESSION = os.getenv("ASSISTANT_SESSION", "")   # Pyrogram StringSession
SUPPORT_CHANNEL = os.getenv("SUPPORT_CHANNEL", "https://t.me/+a9hI6lLp4KdjYWJl")