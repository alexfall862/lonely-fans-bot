import json
from collections import Counter
from config.config import TRACKED_TERMS_PATH, PLAYER_MENTION_PATH, MESSAGE_LOG_PATH
from ngram_utils import get_ngrams
def run():
    player_mentions = Counter()
    unigrams = Counter()
    bigrams = Counter()
    trigrams = Counter()

    with open(MESSAGE_LOG_PATH, "r", encoding="utf-8") as f:
        for line in f:
            entry = json.loads(line)
            for name in entry.get("matched_players", []):
                player_mentions[name] += 1
            for word in entry.get("unigrams", []):
                unigrams[word] += 1
            for bi in entry.get("bigrams", []):
                bigrams[bi] += 1
            for tri in entry.get("trigrams", []):
                trigrams[tri] += 1

    with open(PLAYER_MENTION_PATH, "w") as f:
        json.dump(dict(player_mentions), f, indent=2)

    with open(TRACKED_TERMS_PATH, "w") as f:
        json.dump({
            "unigrams": dict(unigrams),
            "bigrams": dict(bigrams),
            "trigrams": dict(trigrams)
        }, f, indent=2)
