from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "GHOST MESSENGER BOT IS ONLINE 👻"
import random
BOT_NAME = "GHOST MESSENGER BOT"
BOT_PREFIX = "/"

OWNER_IDS = ["61573736485396"]

JOKES = [
    "ভালোবাসা অন্ধ, কিন্তু প্রতিবেশী সব দেখে! 😂",
    "পড়তে বসলে ঘুম আসে, ঘুমাতে গেলে পড়া মনে পড়ে! 😆",
    "আমি অলস নই, Power Saving Mode-এ আছি! 👻",
    "আমার ঘুমের সাথে কারো তুলনা হয় না! 😴"
]

ENTERTAINMENT = {
    "dog": ["🐶 ঘেউ ঘেউ! Dog হাজির!", "😂 আজকে তুমি Dog-এর Boss!"],
    "cat": ["🐱 Meowww! Cat হাজির!", "😹 বিড়াল তোমাকে খুঁজছে!"],
    "gay": ["🌈 Be proud, be yourself!", "😂 Spread happiness!"],
    "slap": ["😂 Virtual Slap! মজা করলাম!", "👋 Ghost-এর মজার চড়!"],
    "hug": ["🤗 একটা Virtual Hug!", "❤️ Sending a friendly hug!"],
    "kiss": ["😘 Virtual Kiss!", "😂 Ghost-এর পক্ষ থেকে শুভেচ্ছা!"],
    "love": ["❤️ Love is everywhere!", "💖 Spread love, not hate!"],
    "roast": ["🔥 তোমার WiFi-এর চেয়েও তোমার বুদ্ধি স্লো!", "😂 Google-ও তোমাকে খুঁজে পায় না!"],
    "ship": ["💞 Ghost বলছে, তোমাদের জুটি জমবে!", "😂 Couple matching চলছে!"],
    "dance": ["💃 আজকে নাচের দিন!", "🕺 Ghost Dance Mode ON!"],
    "cry": ["😭 কান্না বন্ধ করো, হাসো!", "🥲 Ghost তোমার পাশে আছে!"],
    "angry": ["😡 Mood OFF!", "😂 রাগ কমাও, Boss!"],
    "pat": ["🫳 বন্ধুত্বপূর্ণ Pat!", "😎 Good job!"],
    "highfive": ["✋ High Five!", "🔥 Give me five!"],
    "kill": ["🎮 Game Over! শুধু গেমের মজা!", "👻 Ghost wins this round!"]
}

COMMANDS = {
    "help": "সব কমান্ড দেখাবে",
    "joke": "মজার কথা",
    "hello": "শুভেচ্ছা",
    "owner": "Bot Owner",
    **{name: f"{name} Entertainment" for name in ENTERTAINMENT}
}

def handle_message(message, sender_id=None):
    message = message.strip()

    if not message.startswith(BOT_PREFIX):
        return None

    parts = message[len(BOT_PREFIX):].lower().split()

    if not parts:
        return None

    command = parts[0]

    if command == "help":
        return "\n".join(
            f"/{name} - {description}"
            for name, description in COMMANDS.items()
        )

    elif command == "joke":
        return random.choice(JOKES)

    elif command == "hello":
        return "Hello! 👻 GHOST BOT তোমার সঙ্গে আছে!"

    elif command == "owner":
        return "Bot Owner: GHOST"

    elif command in ENTERTAINMENT:
        return random.choice(ENTERTAINMENT[command])

    else:
        return "এই কমান্ডটি পাওয়া যায়নি। /help লিখে দেখো।"


if __name__ == "__main__":
    print(f"{BOT_NAME} started!")
    print("Type /help to see commands.")

    while True:
        message = input("You: ")

        if message.lower() == "exit":
            break

        reply = handle_message(message)

        if reply:
            print(f"{BOT_NAME}: {reply}")
