
from os import getenv
from pyrogram import Client
from dotenv import load_dotenv

load_dotenv("config.env", override=True)

class Config:
    API_ID = getenv("API_ID", "")
    API_HASH = getenv("API_HASH", "")
    BOT_TOKEN = getenv("BOT_TOKEN", "")
    BIND_ADDRESS = getenv("BIND_ADDRESS", "0.0.0.0")
    PORT = getenv("PORT", 8080)

Bot = Client(
    name="Bot",
    api_id=Config.API_ID,
    api_hash=Config.API_HASH,
    bot_token=Config.BOT_TOKEN,
    plugins=dict(root="plugins")
)