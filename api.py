from flask import Flask, jsonify
import json, os

app = Flask(__name__)

@app.route("/api/player_mentions")
def player_mentions():
    with open("data/player_mentions.json", "r") as f:
        data = json.load(f)
    return jsonify(data)

@app.route("/api/tracked_terms")
def tracked_terms():
    with open("data/tracked_terms.json", "r") as f:
        data = json.load(f)
    return jsonify(data)

@app.route("/")
def up():
    return {"status": "up"}

@app.route("/callback")
def callback():
    return {"success":"true"}

@app.route("/api/messages")
def messages():
    with open("data/message_log.jsonl", "r") as f:
        return jsonify([json.loads(line) for line in f])
