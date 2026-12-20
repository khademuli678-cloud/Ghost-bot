# GHOST MESSENGER BOT
# Version 1.0.0

import os
import requests
from flask import Flask, request

app = Flask(__name__)

PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "ghost_verify_2026")

def send_message(user_id, message):
    url = "https://graph.facebook.com/v21.0/me/messages"
    headers = {"Content-Type": "application/json"}
    params = {"access_token": PAGE_ACCESS_TOKEN}

    data = {
        "recipient": {"id": user_id},
        "message": {"text": message}
    }

    requests.post(url, headers=headers, params=params, json=data)

@app.route("/", methods=["GET"])
def home():
    return "GHOST MESSENGER BOT IS RUNNING 👻"

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge", "")
    return "Verification failed", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    if data.get("object") == "page":
        for entry in data.get("entry", []):
            for event in entry.get("messaging", []):
                sender = event.get("sender", {}).get("id")
                message = event.get("message", {}).get("text", "")

                if not sender or not message:
                    continue

                text = message.lower().strip()

                if text == "/help":
                    reply = (
                        "👻 GHOST BOT ULTRA\n"
                        "Commands:\n"
                        "/help - Help\n"
                        "/owner - Owner Info\n"
                        "/status - Bot Status"
                    )
                elif text == "/owner":
                    reply = "👑 GHOST BOT OWNER"
                elif text == "/status":
                    reply = "🟢 GHOST BOT ONLINE"
                else:
                    reply = "👻 Ghost Bot Active! তোমার মেসেজ পেয়েছি।"

                send_message(sender, reply)

    return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
