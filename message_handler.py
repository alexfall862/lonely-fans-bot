import json
import re
from config.config import TRACKED_TERMS_PATH, PLAYER_NAME_MAP, MESSAGE_LOG_PATH
from ngram_utils import get_ngrams

with open("config/stopwords.txt", "r") as f:
    STOPWORDS = set(word.strip() for word in f)

def update_tracking(content):
    content = re.sub(r'[^\w\s]', '', content.lower())
    words = content.split()

    filtered_words = [w for w in words if len(w) > 2 and w.isalpha() and w not in STOPWORDS]
    mentioned_names = extract_player_mentions(content, words)

    return mentioned_names, filtered_words  # ✅ Now we return this

def extract_player_mentions(content, words):
    mentioned = set()
    for word in words:
        if word in PLAYER_NAME_MAP:
            mentioned.add(PLAYER_NAME_MAP[word])
    for full_name in PLAYER_NAME_MAP.values():
        if full_name.lower() in content:
            mentioned.add(full_name)
    return mentioned

def log_message_metadata(message, mentioned_players, unigrams, bigrams, trigrams):
    log_entry = {
        "message_id": str(message.id),
        "timestamp": str(message.created_at),
        "author": f"{message.author.name}#{message.author.discriminator}",
        "channel": message.channel.name if hasattr(message.channel, "name") else "dm",
        "content": message.content,
        "matched_players": list(set(mentioned_players)),
        "unigrams": unigrams,
        "bigrams": bigrams,
        "trigrams": trigrams
    }

    with open(MESSAGE_LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(log_entry) + "\n")


async def handle_message(message):
    content = message.content
    mentioned_names, unigrams = update_tracking(content)    
    bigrams = [' '.join(pair) for pair in get_ngrams(unigrams, 2)]
    trigrams = [' '.join(pair) for pair in get_ngrams(unigrams, 3)]
    log_message_metadata(message, mentioned_names, unigrams, bigrams, trigrams)
    import os
    if os.getenv("REBUILD_ON_MESSAGE") == "true":
        import rebuild_counters
        rebuild_counters.run()
    
