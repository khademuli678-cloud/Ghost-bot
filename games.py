import random

QUIZ = [
    {
        "q": "বাংলাদেশের রাজধানী কোনটি?",
        "options": "A. ঢাকা\nB. চট্টগ্রাম\nC. খুলনা",
        "answer": "a"
    },
    {
        "q": "ফুটবলে এক দলে কয়জন খেলোয়াড় থাকে?",
        "options": "A. 9\nB. 11\nC. 12",
        "answer": "b"
    },
    {
        "q": "সূর্য কোন দিক থেকে ওঠে?",
        "options": "A. পশ্চিম\nB. উত্তর\nC. পূর্ব",
        "answer": "c"
    }
]

guess_games = {}


def game_command(command, uid="default"):
    command = command.lower().strip().replace("/", "")

    if command == "quiz":
        q = random.choice(QUIZ)
        return (
            "🧠 GHOST QUIZ\n\n"
            + q["q"] + "\n"
            + q["options"]
            + "\n\nউত্তর দিতে লিখো: /answer a/b/c"
        )

    elif command == "guess":
        number = random.randint(1, 10)
        guess_games[uid] = number
        return "🔢 NUMBER GUESS GAME\n১ থেকে ১০-এর মধ্যে একটি সংখ্যা Guess করো!\nলিখো: /guessnum সংখ্যা"

    elif command.startswith("guessnum "):
        if uid not in guess_games:
            return "আগে /guess লিখে Game শুরু করো!"

        try:
            number = int(command.split()[1])
        except (ValueError, IndexError):
            return "একটি সংখ্যা দাও! যেমন: /guessnum 5"

        if number == guess_games[uid]:
            del guess_games[uid]
            return "🎉 অসাধারণ! তুমি সঠিক সংখ্যা ধরেছো!"
        elif number < guess_games[uid]:
            return "⬆️ আরও বড় সংখ্যা চেষ্টা করো!"
        else:
            return "⬇️ আরও ছোট সংখ্যা চেষ্টা করো!"

    elif command == "love":
        return "❤️ LOVE CALCULATOR\nএটি শুধু মজার জন্য!\nব্যবহার: /love নাম1 নাম2"

    elif command.startswith("love "):
        names = command[5:].split()
        if len(names) < 2:
            return "দুটি নাম দাও! যেমন: /love Mugdho Messi"

        score = random.randint(1, 100)
        return f"❤️ {names[0]} + {names[1]}\n💘 Fun Score: {score}%"

    elif command == "battle":
        player = random.randint(10, 100)
        ghost = random.randint(10, 100)

        if player > ghost:
            result = "🏆 তুমি জিতেছো!"
        elif player < ghost:
            result = "👻 Ghost জিতেছে!"
        else:
            result = "🤝 Match Draw!"

        return (
            "⚔️ GHOST BATTLE\n"
            f"তোমার Power: {player}\n"
            f"Ghost Power: {ghost}\n\n"
            + result
        )

    elif command == "dice":
        return f"🎲 তোমার Dice Number: {random.randint(1, 6)}"

    return "❌ Game Command পাওয়া যায়নি!"
