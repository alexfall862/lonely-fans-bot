# main.py
import asyncio
from threading import Thread
from waitress import serve
import os
from bot import client
from api import app
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
if not DISCORD_TOKEN:
    raise ValueError("DISCORD_TOKEN is not set in the environment.")

def run_api():
    port = int(os.getenv("PORT", 5000))
    serve(app, host="0.0.0.0", port=port)

async def run_bot():
    await client.start(DISCORD_TOKEN)

if __name__ == "__main__":
    Thread(target=run_api, daemon=True).start()  # daemon=True so it doesn't block exit
    asyncio.run(run_bot())
