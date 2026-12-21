import os
from flask import Flask, request

from config import BOT_NAME, PREFIX
from prefix import prefix_command
from help import help_command
from funny import funny_command
from entertainment import entertainment_command
from welcome import welcome_message
from games import game_command
from song import song_command
from pic import pic_command

app = Flask(__name__)

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "ghost_verify")

@app.route("/", methods=["GET"])
def home():
    return f"{BOT_NAME} is running!"

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")

        if token == VERIFY_TOKEN:
            return challenge or ""

        return "Verification failed", 403

    data = request.get_json(silent=True) or {}

    # Process incoming webhook events here.
    return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
