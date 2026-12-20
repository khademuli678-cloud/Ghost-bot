import os
import time
import requests
from flask import Flask, request

from prefix import prefix_command
from help import help_command
from funny import funny_command
from entertainment import entertainment_command
from welcome import welcome_message
from games import game_command
from song import song_command
from pic import pic_command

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

    except requests.RequestException as error:
        print("Send error:", error)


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
            original_text = message.get("text", "").strip()
            text = original_text.lower()

            if not text:
                continue

            now = time.time()

            if now - last_messages.get(sender, 0) < 2:
                continue

            last_messages[sender] = now

            # PREFIX / INFO
            if text in ["/", "/info"]:
                reply = (
                    prefix_command()
                    + "\n\n🎬 ANIME VIDEO:\n"
                    + VIDEO_URL
                )

            # HELP
            elif text == "/help":
                reply = (
                    help_command()
                    + "\n\n🎮 GAMES\n"
                    + "/games\n/quiz\n/answer a\n"
                    + "/guess\n/guessnum 5\n"
                    + "/battle\n/dice\n/lovecalc name1 name2\n"
                    + "\n🖼️ MEDIA\n"
                    + "/pic Messi\n/song\n/video\n/welcome"
                )

            # FUNNY
            elif text in [
                "/funny", "/joke", "/dialogue",
                "/attitude", "/troll", "/roast"
            ]:
                reply = funny_command(text.replace("/", ""))

            # ENTERTAINMENT
            elif text in [
                "/dog", "/cat", "/slap", "/hug",
                "/love", "/ship", "/dance", "/cry",
                "/angry", "/pat", "/highfive"
            ]:
                reply = entertainment_command(text)

            # GAMES
            elif (
                text in [
                    "/games", "/quiz", "/answer",
                    "/guess", "/battle", "/dice",
                    "/lovecalc"
                ]
                or text.startswith((
                    "/answer ",
                    "/guessnum ",
                    "/lovecalc "
                ))
            ):
                game_text = text

                if text.startswith("/lovecalc"):
                    game_text = text.replace(
                        "/lovecalc", "/love", 1
                    )

                reply = game_command(game_text, sender)

            # SONG
            elif text == "/song":
                reply = song_command()

            # PIC
            elif text == "/pic" or text.startswith("/pic "):
                reply = pic_command(original_text)

            # WELCOME
            elif text == "/welcome":
                reply = welcome_message()

            # OWNER
            elif text == "/owner":
                reply = (
                    "👑 BOT OWNER: GHOST\n"
                    "💻 DEVELOPER: MUGDHO"
                )

            # STATUS
            elif text == "/status":
                reply = "🟢 GHOST BOT IS ONLINE"

            # VIDEO
            elif text == "/video":
                reply = "🎬 WATCH VIDEO:\n" + VIDEO_URL

            # NORMAL MESSAGES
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
