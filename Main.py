import os
import random
import requests
from flask import Flask, request

app = Flask(__name__)

BOT_NAME = "GHOST MESSENGER BOT"
PREFIX = "/"

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
GRAPH_API_VERSION = os.getenv("GRAPH_API_VERSION")
OWNER_PSIDS = [
    x.strip()
    for x in os.getenv("OWNER_PSIDS", "").split(",")
    if x.strip()
]

QUIZ = [
    ("বাংলাদেশের রাজধানী কোনটি?", ["ঢাকা", "খুলনা", "সিলেট"], "a"),
    ("ফুটবল দলে কয়জন খেলোয়াড় থাকে?", ["৯", "১১", "১২"], "b"),
    ("পৃথিবীর উপগ্রহ কোনটি?", ["সূর্য", "মঙ্গল", "চাঁদ"], "c"),
]

quiz_state = {}

FUNNY = [
    "তোর WiFi-ও তোকে দেখে Disconnect হয়ে যায়! 😂",
    "এত ভাব নিস কেন? Google-ও তোকে চেনে না! 🤣",
    "তোর ঘুমের সাথে কোনো প্রতিযোগিতা চলে না! 😴",
]

JOKES = [
    "শিক্ষক: পড়া শিখেছো? ছাত্র: জি, বইয়ের কভার পর্যন্ত! 😂",
    "বন্ধু: কেমন আছিস? আমি: চার্জ ১%, আশা ১০০%! 🤣",
]

ATTITUDE = [
    "নিজের মতো চলি, কারো কপি নই! 😎",
    "চুপ থাকা মানে দুর্বলতা নয়! 👑",
]

ENTERTAINMENT = {
    "dog": ["🐶 Woof woof!"],
    "cat": ["🐱 Meow meow!"],
    "slap": ["একটা ভার্চুয়াল থাপ্পড়! 😂"],
    "hug": ["🤗 Virtual hug!"],
    "dance": ["💃🎶 Dance time!"],
    "cry": ["😭 মন খারাপ করো না!"],
    "angry": ["😡 এত রাগ কেন?"],
    "pat": ["👏 ভালো করেছো!"],
    "highfive": ["🙌 High five!"],
}

SONGS = {
    "bangla": "https://www.youtube.com/results?search_query=Bangla+popular+songs",
    "hindi": "https://www.youtube.com/results?search_query=Hindi+popular+songs",
    "english": "https://www.youtube.com/results?search_query=English+popular+songs",
    "sad": "https://www.youtube.com/results?search_query=Sad+songs",
    "rap": "https://www.youtube.com/results?search_query=Rap+songs",
}

def help_text():
    return f"""
👻 {BOT_NAME}
━━━━━━━━━━━━━━
😂 FUNNY
/funny
/joke
/attitude

🎭 FUN
/dog
/cat
/slap
/hug
/dance
/cry
/angry
/pat
/highfive

🎮 GAMES
/quiz
/answer a
/guess
/dice
/lovecalc name1 name2

🎵 MEDIA
/song
/song bangla
/song hindi
/pic Messi

⚙️ BOT
/info
/owner
/status
/help
━━━━━━━━━━━━━━
"""

def handle_message(message, sender):
    command = message.strip()

    if not command.startswith(PREFIX):
        return None

    parts = command[1:].split(maxsplit=1)
    name = parts[0].lower() if parts else ""
    args = parts[1] if len(parts) > 1 else ""

    if name == "help":
        return help_text()

    if name in ("info", "prefix"):
        return (
            f"👻 {BOT_NAME}\n"
            f"Prefix: {PREFIX}\n"
            "Version: 1.0\n"
            "Status: Active"
        )

    if name == "status":
        return "✅ GHOST BOT is online!"

    if name == "owner":
        return "👑 Owner: GHOST"

    if name in ("funny", "roast", "troll"):
        return random.choice(FUNNY)

    if name == "joke":
        return random.choice(JOKES)

    if name in ("attitude", "dialogue"):
        return random.choice(ATTITUDE)

    if name in ENTERTAINMENT:
        return random.choice(ENTERTAINMENT[name])

    if name == "quiz":
        q, options, answer = random.choice(QUIZ)
        quiz_state[sender] = answer
        return (
            f"🧠 QUIZ TIME!\n{q}\n"
            f"A. {options[0]}\n"
            f"B. {options[1]}\n"
            f"C. {options[2]}\n"
            "উত্তর দাও: /answer a"
        )

    if name == "answer":
        answer = quiz_state.get(sender)
        if not answer:
            return "আগে /quiz লিখে প্রশ্ন নাও।"
        quiz_state.pop(sender, None)
        if args.lower() == answer:
            return "🎉 সঠিক উত্তর! অভিনন্দন!"
        return f"❌ ভুল উত্তর! সঠিক উত্তর: {answer.upper()}"

    if name == "guess":
        return "🎯 ১ থেকে ১০-এর মধ্যে একটি সংখ্যা মনে করো। /guessnum 5 দিয়ে অনুমান করো।"

    if name == "guessnum":
        try:
            number = int(args)
            if not 1 <= number <= 10:
                return "১ থেকে ১০-এর মধ্যে সংখ্যা দাও।"
            secret = random.randint(1, 10)
            if number == secret:
                return "🎉 সঠিক ধরেছো!"
            return f"❌ হয়নি! সংখ্যাটি ছিল {secret}। আবার /guess দাও।"
        except ValueError:
            return "ব্যবহার: /guessnum 5"

    if name == "dice":
        return f"🎲 তুমি পেয়েছো: {random.randint(1, 6)}"

    if name == "lovecalc":
        names = args.split()
        if len(names) < 2:
            return "ব্যবহার: /lovecalc name1 name2"
        return f"❤️ {names[0]} + {names[1]} = {random.randint(50, 100)}% (শুধু মজার জন্য!)"

    if name == "song":
        category = args.lower() or "bangla"
        link = SONGS.get(category)
        if not link:
            return "ব্যবহার: /song bangla অথবা /song hindi"
        return f"🎵 {category.title()} songs:\n{link}"

    if name == "pic":
        if not args:
            return "ব্যবহার: /pic Messi"
        from urllib.parse import quote
        return "🖼️ ছবি খুঁজুন:\nhttps://www.google.com/search?tbm=isch&q=" + quote(args)

    if name == "welcome":
        return f"👋 Welcome to {BOT_NAME}! 🎉"

    if name in ("owneronly", "restart", "broadcast"):
        if sender not in OWNER_PSIDS:
            return "⛔ এই কমান্ড শুধু Owner ব্যবহার করতে পারবে।"
        return "⚙️ এই কমান্ডটি এখনো চালু করা হয়নি।"

    return "❌ Command পাওয়া যায়নি। /help লিখো।"


def send_message(recipient, message):
    if not PAGE_ACCESS_TOKEN or not GRAPH_API_VERSION:
        print("Missing PAGE_ACCESS_TOKEN or GRAPH_API_VERSION")
        return

    url = (
        f"https://graph.facebook.com/"
        f"{GRAPH_API_VERSION}/me/messages"
    )

    payload = {
        "recipient": {"id": recipient},
        "message": {"text": message}
    }

    response = requests.post(
        url,
        params={"access_token": PAGE_ACCESS_TOKEN},
        json=payload,
        timeout=20
    )

    print("Messenger response:", response.status_code, response.text)


@app.route("/", methods=["GET"])
def home():
    return f"{BOT_NAME} is running!"


@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")

        if VERIFY_TOKEN and token == VERIFY_TOKEN:
            return challenge or ""

        return "Verification failed", 403

    data = request.get_json(silent=True) or {}

    for entry in data.get("entry", []):
        for event in entry.get("messaging", []):
            sender = event.get("sender", {}).get("id")
            message = event.get("message", {})

            if not sender or message.get("is_echo"):
                continue

            text = message.get("text", "")
            if text:
                reply = handle_message(text, sender)
                if reply:
                    send_message(sender, reply)

    return "EVENT_RECEIVED", 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
