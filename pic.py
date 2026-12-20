import requests
from urllib.parse import quote

def pic_command(command):
    query = command.replace("/pic", "", 1).strip()

    if not query:
        return (
            "🖼️ GHOST IMAGE SEARCH\n\n"
            "ছবির নাম লিখে সার্চ করো!\n\n"
            "উদাহরণ:\n"
            "/pic Messi\n"
            "/pic Anime Boy\n"
            "/pic Football\n"
            "/pic Nature"
        )

    try:
        url = "https://www.google.com/search?tbm=isch&q=" + quote(query)

        return (
            f"🖼️ GHOST PIC SEARCH\n"
            f"━━━━━━━━━━━━━━━━━━\n"
            f"🔍 Search: {query}\n\n"
            f"📸 ছবিগুলো দেখতে এখানে যাও:\n{url}\n\n"
            "👻 POWERED BY GHOST BOT"
        )

    except Exception:
        return "❌ ছবি সার্চ করা যাচ্ছে না। পরে চেষ্টা করো!"
