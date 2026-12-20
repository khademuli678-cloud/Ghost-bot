import os
import time
import requests
from flask import Flask, request

from prefix import prefix_command
from help import help_command
from funny import funny_command
from entertainment import entertainment_command
from welcome import welcome_message

app = Flask(__name__)

TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VERIFY = os.getenv("VERIFY_TOKEN", "ghost_verify_2026")

GRAPH = "https://graph.facebook.com/v21.0/me/messages"
last_messages = {}

# Original Prefix video - unchanged
VIDEO_URL = "https://youtube.com/shorts/QalX73pxT6s?si=pNAjrCsg-G1XAMi6"


def send(uid, message):
    if not TOKEN:
        return

    try:
        response = requests.post(
            GRAPH,
            params={"access_token": TOKEN},
            json={
                "recipient": {"id": uid},
                "message": {"text": message}
            },
            timeout=15
        )
        response.raise_for_status()
    except requests.RequestException:
        pass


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

            if not sender:
                continue

            message = event.get("message", {})
            text = message.get("text", "").strip().lower()

            if not text:
                continue

            now = time.time()

            if now - last_messages.get(sender, 0) < 2:
                continue

            last_messages[sender] = now

            if text in ["/", "/info"]:
                reply = (
                    prefix_command()
                    + "\n\n🎬 ANIME VIDEO:\n"
                    + VIDEO_URL
                )

            elif text == "/welcome":
                reply = welcome_message()

            elif text == "/help":
                reply = help_command()

            elif text in [
                "/funny", "/joke", "/dialogue",
                "/attitude", "/troll", "/roast"
            ]:
                reply = funny_command(text.replace("/", ""))

            elif text in [
                "/dog", "/cat", "/slap", "/hug",
                "/love", "/ship", "/dance", "/cry",
                "/angry", "/pat", "/highfive"
            ]:
                reply = entertainment_command(text)

            elif text == "/owner":
                reply = (
                    "👑 BOT OWNER: GHOST\n"
                    "💻 DEVELOPER: MUGDHO"
                )

            elif text == "/status":
                reply = "🟢 GHOST BOT IS ONLINE"

            elif text == "/video":
                reply = "🎬 WATCH VIDEO:\n" + VIDEO_URL

            elif "hello" in text or "হ্যালো" in text:
                reply = "👻 Hello! Welcome to Ghost Bot."

            elif "কেমন আছো" in text:
                reply = "🔥 Ghost Bot ভালো আছে! তুমি কেমন আছো?"

            elif text == "hi":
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
