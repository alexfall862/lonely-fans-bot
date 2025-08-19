# bot.py
import discord
import logging
import os
from dotenv import load_dotenv
from config.config import LOG_FILE_PATH
from message_handler import handle_message

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

log_dir = os.path.dirname(LOG_FILE_PATH)
os.makedirs(log_dir, exist_ok=True)
handler = logging.FileHandler(filename=LOG_FILE_PATH, encoding="utf-8", mode="a")
logging.basicConfig(level=logging.INFO, handlers=[handler])

@client.event
async def on_ready():
    logging.info(f"Bot logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return
    await handle_message(message)

# Don't run the client here anymore!
__all__ = ["client"]
