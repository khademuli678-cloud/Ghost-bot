from config import PREFIX
from prefix import prefix_command
from help import help_command
from funny import funny_command
from entertainment import entertainment
from games import game_command
from song import song_command
from pic import pic_command


def handle_message(text, uid="default"):
    text = text.strip()

    if not text.startswith(PREFIX):
        return None

    command = text[len(PREFIX):].strip()
    parts = command.split(maxsplit=1)
    name = parts[0].lower() if parts else ""

    if name in ["help"]:
        return help_command()

    if name in ["prefix", "info"]:
        return prefix_command()

    if name in [
        "funny", "joke", "dialogue",
        "attitude", "troll", "roast"
    ]:
        return funny_command(name)

    if name in [
        "dog", "cat", "slap", "hug",
        "love", "ship", "dance", "cry",
        "angry", "pat", "highfive"
    ]:
        return entertainment(name)

    if name in [
        "quiz", "answer", "guess",
        "guessnum", "battle", "dice", "games"
    ]:
        return game_command(command, uid)

    if name == "lovecalc":
        return game_command(
            "love " + (parts[1] if len(parts) > 1 else ""),
            uid
        )

    if name == "song":
        return song_command()

    if name == "pic":
        return pic_command("/" + command)

    return "❌ Command পাওয়া যায়নি! /help লিখো।"
