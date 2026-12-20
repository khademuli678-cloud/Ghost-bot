
import random

WELCOME_VIDEO = "https://youtube.com/shorts/s49fDLPyMlU?si=pQk1wR2R95yKyPUO"

WELCOME_MESSAGES = [
    "🚨 OYYYY! নতুন মেম্বার এন্ট্রি নিছে! 😂\n🔥 Welcome to GHOST FAMILY!\n😈 বেশি ভাব নিও না, এখানে সবাই একটু পাগল!",
    "👀 আরে আরে! নতুন অতিথি!\n💀 GHOST FAMILY-তে স্বাগতম!\n😎 Enjoy করো, Boss!",
    "🎉 নতুন মুখ দেখা যাচ্ছে!\n👻 Welcome to our crazy family!\n😂 হাসিখুশি থাকো, ঝামেলা করো না!"
]

def welcome_message(name="New Member"):
    message = random.choice(WELCOME_MESSAGES)
    return f"{message}\n\n🎬 তোমার Welcome Video:\n{WELCOME_VIDEO}"
