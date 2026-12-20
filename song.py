import random

SONGS = {
    "বাংলা": [
        "https://www.youtube.com/results?search_query=Bangla+popular+songs",
    ],
    "হিন্দি": [
        "https://www.youtube.com/results?search_query=Hindi+popular+songs",
    ],
    "ইংরেজি": [
        "https://www.youtube.com/results?search_query=English+popular+songs",
    ],
    "Rap": [
        "https://www.youtube.com/results?search_query=Rap+songs",
    ],
    "Sad": [
        "https://www.youtube.com/results?search_query=Sad+songs",
    ],
    "Love": [
        "https://www.youtube.com/results?search_query=Love+songs",
    ],
    "Attitude": [
        "https://www.youtube.com/results?search_query=Attitude+songs",
    ],
    "DJ Remix": [
        "https://www.youtube.com/results?search_query=DJ+Remix+songs",
    ]
}

def song_command():
    message = "🎵 GHOST MUSIC CENTER\n"
    message += "━━━━━━━━━━━━━━━━━━\n\n"

    for category, links in SONGS.items():
        message += f"🎧 {category}\n{random.choice(links)}\n\n"

    message += "👻 POWERED BY GHOST BOT"
    return message
