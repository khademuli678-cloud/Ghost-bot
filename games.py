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
    },
    {
        "q": "বাংলাদেশের জাতীয় ফুল কোনটি?",
        "options": "A. গোলাপ\nB. শাপলা\nC. জবা",
        "answer": "b"
    },
    {
        "q": "এক সপ্তাহে কয় দিন?",
        "options": "A. 5\nB. 6\nC. 7",
        "answer": "c"
    }
]

guess_games = {}
quiz_games = {}


def game_command(command, uid="default"):
    command = command.lower().strip()

    if command.startswith("/"):
        command = command[1:]

    # QUIZ GAME
    if command == "quiz":
        guess_games.pop(uid, None)

        q = random.choice(QUIZ)
        quiz_games[uid] = q["answer"]

        return (
            "🧠 GHOST QUIZ\n"
            "━━━━━━━━━━━━━━\n\n"
            + q["q"] + "\n\n"
            + q["options"]
            + "\n\n✍️ উত্তর দাও:\n/answer a"
        )

    elif command.startswith("answer"):
        parts = command.split()

        if uid not in quiz_games:
            return "❌ আগে /quiz দিয়ে Game শুরু করো!"

        if len(parts) != 2 or parts[1] not in ["a", "b", "c"]:
            return "⚠️ উত্তর দাও: /answer a অথবা b অথবা c"

        correct = quiz_games.pop(uid)

        if parts[1] == correct:
            return "🎉 সঠিক উত্তর! তুমি জিতেছো!\n🏆 GHOST QUIZ WINNER!"
        else:
            return (
                "❌ ভুল উত্তর!\n"
                f"সঠিক উত্তর: {correct.upper()}\n"
                "😎 আবার চেষ্টা করো!"
            )

    # NUMBER GUESS
    elif command == "guess":
        quiz_games.pop(uid, None)
        guess_games[uid] = random.randint(1, 10)

        return (
            "🔢 GHOST NUMBER GUESS\n"
            "━━━━━━━━━━━━━━\n"
            "১ থেকে ১০-এর মধ্যে একটি সংখ্যা Guess করো!\n\n"
            "✍️ লিখো: /guessnum 5"
        )

    elif command.startswith("guessnum"):
        parts = command.split()

        if uid not in guess_games:
            return "❌ আগে /guess দিয়ে Game শুরু করো!"

        if len(parts) != 2:
            return "⚠️ একটি সংখ্যা দাও! যেমন: /guessnum 5"

        try:
            number = int(parts[1])
        except ValueError:
            return "❌ শুধু সংখ্যা ব্যবহার করো!"

        if not 1 <= number <= 10:
            return "⚠️ ১ থেকে ১০-এর মধ্যে সংখ্যা দাও!"

        target = guess_games[uid]

        if number == target:
            del guess_games[uid]
            return "🎉 অসাধারণ! তুমি সঠিক সংখ্যা ধরেছো!\n🏆 YOU WIN!"

        elif number < target:
            return "⬆️ আরও বড় সংখ্যা চেষ্টা করো!"

        else:
            return "⬇️ আরও ছোট সংখ্যা চেষ্টা করো!"

    # LOVE CALCULATOR
    elif command == "love":
        return "❤️ LOVE CALCULATOR\nব্যবহার: /love নাম1 নাম2"

    elif command.startswith("love "):
        names = command[5:].split()

        if len(names) < 2:
            return "❌ দুটি নাম দাও!\nযেমন: /love Mugdho Messi"

        score = random.randint(1, 100)

        return (
            "❤️ GHOST LOVE CALCULATOR\n"
            "━━━━━━━━━━━━━━\n"
            f"💘 {names[0]} + {names[1]}\n"
            f"🔥 Fun Score: {score}%\n\n"
            "😂 এটি শুধু মজার জন্য!"
        )

    # BATTLE GAME
    elif command == "battle":
        quiz_games.pop(uid, None)
        guess_games.pop(uid, None)

        player = random.randint(10, 100)
        ghost = random.randint(10, 100)

        if player > ghost:
            result = "🏆 তুমি জিতেছো!"
        elif player < ghost:
            result = "👻 GHOST জিতেছে!"
        else:
            result = "🤝 MATCH DRAW!"

        return (
            "⚔️ GHOST BATTLE\n"
            "━━━━━━━━━━━━━━\n"
            f"👤 Player Power: {player}\n"
            f"👻 Ghost Power: {ghost}\n\n"
            + result
        )

    # DICE GAME
    elif command == "dice":
        number = random.randint(1, 6)

        return (
            "🎲 GHOST DICE GAME\n"
            "━━━━━━━━━━━━━━\n"
            f"🎯 তোমার Dice Number: {number}\n"
            "🔥 আবার খেলতে /dice লিখো!"
        )

    elif command == "games":
        return (
            "👻 GHOST GAME CENTER\n"
            "━━━━━━━━━━━━━━\n"
            "🧠 /quiz\n"
            "🔢 /guess\n"
            "❤️ /love নাম1 নাম2\n"
            "⚔️ /battle\n"
            "🎲 /dice\n"
            "━━━━━━━━━━━━━━"
        )

    return "❌ Game Command পাওয়া যায়নি!"
