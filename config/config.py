import os
import json

LOG_FILE_PATH = os.path.join("data", "bot.log")
TRACKED_TERMS_PATH = os.path.join("data", "tracked_terms.json")
PLAYER_MENTION_PATH = os.path.join("data", "player_mentions.json")
MESSAGE_LOG_PATH = "data/message_log.jsonl"

with open("config/players.json", "r") as f:
    PLAYER_NAMES = json.load(f)  # List of full names

# Create a mapping of last names to full names for reverse matching
PLAYER_NAME_MAP = {name.split()[-1].lower(): name for name in PLAYER_NAMES}