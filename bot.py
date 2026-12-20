import os
import time
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VERIFY = os.getenv("VERIFY_TOKEN", "ghost_verify_2026")
OWNER_ID = os.getenv("OWNER_ID", "")

GRAPH = "https://graph.facebook.com/v21.0/me/messages"
last_messages = {}

def send(uid, message):
    if not TOKEN:
        return
    requests.post(
        GRAPH,
        params={"access_token": TOKEN},
        json={
            "recipient": {"id": uid},
            "message": {"text": message}
        },
        timeout=15
    )

def send_video(uid, url):
    if not TOKEN:
        return
    requests.post(
        GRAPH,
        params={"access_token": TOKEN},
        json={
            "recipient": {"id": uid},
            "message": {
                "attachment": {
                    "type": "video",
                    "payload": {"url": url}
                }
            }
        },
        timeout=20
    )

@app.route("/", methods=["GET"])
def home():
    return "👻 GHOST BOT ULTRA ONLINE"

@app.route("/webhook", methods=["GET"])
def verify_webhook():
    if request.args.get("hub.verify_token") == VERIFY:
        return request.args.get("hub.challenge", ""), 200
    return "Verification failed", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}

    if data.get("object") != "page":
        return "IGNORED", 404

    for entry in data.get("entry", []):
        for event in entry.get("messaging", []):
            sender = event.get("sender", {}).get("id")
            if not sender or sender == OWNER_ID:
                continue

            message = event.get("message", {})
            text = message.get("text", "").strip().lower()

            if not text:
                continue

            now = time.time()

            # Spam protection
            if now - last_messages.get(sender, 0) < 2:
                continue

            last_messages[sender] = now

            if text == "/help":
                reply = (
                    "👻 GHOST BOT ULTRA\n"
                    "/help - Commands\n"
                    "/owner - Owner\n"
                    "/status - Bot Status\n"
                    "/welcome - Welcome\n"
                    "/video - Video Help\n"
                    "/fun - Fun Message"
                )

            elif text == "/owner":
                reply = "👑 GHOST BOT OWNER"

            elif text == "/status":
                reply = "🟢 GHOST BOT IS ONLINE"

            elif text == "/welcome":
                reply = "👋 Welcome to GHOST BOT!"

            elif text == "/fun":
                reply = "😎 Ghost never sleeps! 👻"

            elif text == "/video":
                reply = "🎬 Video feature: use the configured video URL."

            elif "hello" in text or "হ্যালো" in text:
                reply = "👻 Hello! Welcome to Ghost Bot."

            elif "কেমন আছো" in text:
                reply = "🔥 Ghost Bot ভালো আছে! তুমি কেমন আছো?"

            elif "hi" in text:
                reply = "⚡ Hey! Ghost Bot is here."

            else:
                reply = "👻 তোমার মেসেজ পেয়েছি!"

            send(sender, reply)

    return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000))
    )
