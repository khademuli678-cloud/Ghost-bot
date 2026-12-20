import random

ENTERTAINMENT = {
    "dog": [
        "🐶 ঘেউ ঘেউ! Dog হাজির!",
        "😂 আজকে তুমি Dog-এর Boss!"
    ],
    "cat": [
        "🐱 Meowww! Cat হাজির!",
        "😹 বিড়াল তোমাকে খুঁজছে!"
    ],
    "gay": [
        "🌈 Be proud, be yourself!",
        "😂 Ghost says: Spread happiness!"
    ],
    "slap": [
        "😂 Virtual Slap! মজা করলাম!",
        "👋 সাবধান! Ghost-এর মজার চড়!"
    ],
    "hug": [
        "🤗 একটা Virtual Hug!",
        "❤️ Sending a friendly hug!"
    ],
    "kiss": [
        "😘 Virtual Kiss!",
        "😂 Ghost-এর পক্ষ থেকে মজার শুভেচ্ছা!"
    ],
    "love": [
        "❤️ Love is everywhere!",
        "💖 Spread love, not hate!"
    ],
    "roast": [
        "🔥 তোমার WiFi-এর চেয়েও তোমার বুদ্ধি স্লো!",
        "😂 তুমি এত ব্যস্ত, Google-ও তোমাকে খুঁজে পায় না!"
    ],
    "ship": [
        "💞 Ghost বলছে, তোমাদের জুটি জমবে!",
        "😂 Couple matching চলছে!"
    ],
    "dance": [
        "💃 আজকে নাচের দিন!",
        "🕺 Ghost Dance Mode ON!"
    ],
    "cry": [
        "😭 কান্না বন্ধ করো, হাসো!",
        "🥲 Ghost তোমার পাশে আছে!"
    ],
    "angry": [
        "😡 Mood OFF!",
        "😂 রাগ কমাও, Boss!"
    ],
    "pat": [
        "🫳 মাথায় বন্ধুত্বপূর্ণ Pat!",
        "😎 Good job!"
    ],
    "highfive": [
        "✋ High Five!",
        "🔥 Give me five!"
    ],
    "kill": [
        "🎮 Game Over! শুধু গেমের মজা!",
        "👻 Ghost wins this round!"
    ]
}


def entertainment(command):
    command = command.lower().strip().replace("/", "")

    if command in ENTERTAINMENT:
        return random.choice(ENTERTAINMENT[command])

    return None
