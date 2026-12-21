import os
import requests
from flask import Flask, request

from config import BOT_NAME, PREFIX
from handler import handle_message

app = Flask(__name__)

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "ghost_verify")
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")


@app.route("/", methods=["GET"])
def home():
    return f"{BOT_NAME} is running!"


def send_message(recipient_id, message):
    if not PAGE_ACCESS_TOKEN:
        return

    url = "https://graph.facebook.com/vXX.X/me/messages"

    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": message}
    }

    requests.post(
        url,
        params={"access_token": PAGE_ACCESS_TOKEN},
        json=payload,
        timeout=15
    )


@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")

        if token == VERIFY_TOKEN:
            return challenge or ""

        return "Verification failed", 403

    data = request.get_json(silent=True) or {}

    for entry in data.get("entry", []):
        for event in entry.get("messaging", []):
            sender = event.get("sender", {}).get("id")
            message = event.get("message", {})
            text = message.get("text", "")

            if sender and text:
                reply = handle_message(text, sender)

                if reply:
                    send_message(sender, reply)

    return "EVENT_RECEIVED", 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
