import os
import random

BOT_NAME = "GHOST MESSENGER BOT"
BOT_PREFIX = "/"

OWNER_IDS = [
    "61573736485396"
]

COMMANDS = {
    "help": "সব কমান্ড দেখাবে",
    "ping": "Bot চালু আছে কি না দেখাবে",
    "joke": "একটি মজার কথা বলবে",
    "hello": "সালাম ও শুভেচ্ছা জানাবে",
    "owner": "Bot Owner দেখাবে"
}

JOKES = [
    "ভালোবাসা অন্ধ, কিন্তু প্রতিবেশী সব দেখে!",
    "পড়তে বসলে ঘুম আসে, ঘুমাতে গেলে পড়া মনে পড়ে!",
    "আমি অলস নই, আমি Power Saving Mode-এ আছি!"
]

def handle_message(message, sender_id=None):
    message = message.strip()

    if not message.startswith(BOT_PREFIX):
        return None

    command = message[len(BOT_PREFIX):].lower()

    if command == "help":
        return "\n".join(
            f"/{name} - {description}"
            for name, description in COMMANDS.items()
        )

    elif command == "ping":
        return "GHOST BOT is ONLINE!"

    elif command == "joke":
        return random.choice(JOKES)

    elif command == "hello":
        return "Hello! 👻 GHOST BOT তোমার সঙ্গে আছে!"

    elif command == "owner":
        return "Bot Owner: GHOST"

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
