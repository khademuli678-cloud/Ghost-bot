import random

MESSAGES = {
    "funny": [
        "😂 তোমার WiFi-এর Speed আর তোমার চিন্তা একই রকম!",
        "🤣 তুমি এত Slow, কচ্ছপও তোমাকে দেখে Motivation পায়!",
        "👻 Ghost বলছে, আগে নিজের Software Update করো!",
        "😎 তুমি Hero হতে চাও, কিন্তু Comedy তোমাকে ছাড়ে না!",
        "😂 তোমার Luck এখন Airplane Mode-এ!",
        "🤣 তোমার Brain কি এখনো Loading?",
        "🤡 তুমি Online থাকো, কিন্তু বুদ্ধি Offline!",
        "😆 তোমার ঘুমের কোনো ছুটি নেই!",
        "👀 তুমি এত চুপ কেন? Internet শেষ?",
        "😂 তোমার গল্প শুনে Google-ও Confused!",
        "🤣 আজকে তোমার Comedy Unlimited!",
        "😜 তুমি হাসলে পুরো Group-এর Mood ভালো হয়!",
        "🔥 তোমার Presence-ই একটা Entertainment!",
        "👻 Ghost আজকে Full Funny Mode!",
        "😂 তোমার Logic দেখে Calculator-ও অবাক!",
        "🤣 তুমি আসলে Walking Comedy!",
        "😎 তুমি ব্যস্ত, কিন্তু কাজ কোথায়?",
        "🤭 আজকে হাসির কোনো Limit নেই!",
        "😂 তোমার Plan শুনে Plan-ও পালিয়ে গেছে!",
        "🤣 তোমার Confidence দেখে WiFi-ও Full Signal!",
        "😂 তোমার ঘুমের সাথে Alarm-এর শত্রুতা আছে!",
        "🤣 তুমি আসলে Surprise Package!",
        "😜 তোমার কথা শুনে হাসি Auto Start হয়!",
        "👻 Ghost-এরও আজকে হাসতে ইচ্ছা করছে!"
    ],

    "joke": [
        "😂 শিক্ষক: পড়া পারো? ছাত্র: স্যার, বইকে জিজ্ঞেস করেন!",
        "🤣 বন্ধু: কেমন আছিস? উত্তর: চার্জ ২%, বেঁচে আছি!",
        "😆 ডাক্তার: বিশ্রাম নিন। রোগী: তাহলে স্কুল বন্ধ?",
        "😂 মা: ফোন রাখো! ছেলে: ফোন তো আমার বন্ধু!",
        "🤣 শিক্ষক: দেরি কেন? ছাত্র: রাস্তা আমাকে যেতে দেয়নি!",
        "😜 বন্ধু: টাকা আছে? উত্তর: স্বপ্নে অনেক আছে!",
        "😂 বাবা: রেজাল্ট কেমন? ছেলে: রহস্যময়!",
        "🤣 WiFi চলে গেলে সবাই পরিবারের সদস্য হয়ে যায়!",
        "😆 পরীক্ষার হলে কলমও আমাকে চিনতে পারে না!",
        "😂 পড়তে বসলে ঘুমের সাথে দেখা হয়ে যায়!",
        "🤣 বন্ধু: পড়াশোনা কেমন? উত্তর: সম্পর্ক ভালো না!",
        "😂 মা: কী করছো? ছেলে: ভবিষ্যৎ নিয়ে চিন্তা!",
        "😆 Alarm বাজে, কিন্তু ঘুমের কোনো খবর নেই!"
    ],

    "dialogue": [
        "😎 আমি চুপ থাকি, কারণ আমার Silence-ও কথা বলে!",
        "🔥 নিজের গল্প নিজেই লিখি!",
        "👑 Copy নয়, আমি Original!",
        "😈 আমার Mood বুঝতে Google Translate লাগে!",
        "😎 আমার Style আমার নিজের!",
        "🔥 হার মানি না, শিখে আবার শুরু করি!",
        "👻 Ghost কখনো হারায় না!",
        "😏 কথা কম, কাজ বেশি!",
        "⚡ আমার Journey এখনো শেষ হয়নি!",
        "👑 নিজের সম্মান নিজেই রাখতে জানি!",
        "🔥 সময় বদলাবে, গল্পও বদলাবে!",
        "😎 নিজের পরিচয় নিজেই তৈরি করব!"
    ],

    "attitude": [
        "👑 No Crown Needed, Born To Stand Out!",
        "😎 নিজের Level নিজেই তৈরি করি!",
        "🔥 আমার Style আমার পরিচয়!",
        "⚡ Silent Mode, Powerful Mind!",
        "🖤 Respect দিলে Respect পাবে!",
        "😈 আমি কারো Copy নই!",
        "👑 নিজের পথে নিজের নিয়মে!",
        "🚀 Future Loading...",
        "🔥 Dream Big, Stay Original!",
        "😎 Simple Look, Unique Mind!",
        "🖤 Less Talk, More Action!",
        "👑 নিজের Value নিজেই জানি!"
    ],

    "troll": [
        "🤣 তোমার Network-এর চেয়ে তোমার Logic দুর্বল!",
        "😂 Google-ও তোমার প্রশ্নে Confused!",
        "🤡 তুমি কথা বললে Dictionary ছুটি নেয়!",
        "😆 তোমার Plan শুনে Calendar ভয় পায়!",
        "🤣 তোমার Speed দেখে Loading-ও লজ্জা পায়!",
        "😂 তুমি এত Busy, কিন্তু কাজ কোথায়?",
        "🤭 তোমার Brain কি Beta Version?",
        "👻 Ghost-ও তোমার কথা বুঝতে পারেনি!",
        "🤣 তোমার চিন্তা দেখে Calculator বন্ধ!",
        "😂 তোমার Excuse-এর কোনো শেষ নেই!",
        "😜 তোমার Reply কি ডাকযোগে আসে?",
        "🤣 তোমার Logic আজ ছুটিতে গেছে!"
    ],

    "roast": [
        "🔥 তোমার ফোনের Battery তোমার Motivation-এর চেয়ে বেশি টিকে!",
        "😂 তুমি এত Late, Calendar-ও অপেক্ষা করে!",
        "🤣 তোমার Logic দেখে WiFi Disconnect!",
        "🤡 তোমার Confidence Full, কিন্তু Preparation Zero!",
        "😆 তোমার Plan শুনে Plan নিজেই Cancel!",
        "😂 তুমি এত ব্যস্ত, ব্যস্ততাও তোমাকে খুঁজে পায় না!",
        "🔥 তোমার Reply আসতে আসতে Season Change!",
        "🤣 তোমার Speed দেখে কচ্ছপও হাসে!",
        "😜 তোমার Memory কি Temporary?",
        "😂 তোমার Excuse-এর জন্য আলাদা বই লেখা যায়!",
        "🤣 তোমার Luck এখন Update নিচ্ছে!",
        "😎 তোমার কথা শুনে Ghost-ও Silent!"
    ]
}

LAST_MESSAGE = {}

def funny_command(command):
    command = command.lower().strip().replace("/", "")

    if command not in MESSAGES:
        return None

    choices = MESSAGES[command]
    previous = LAST_MESSAGE.get(command)

    available = [msg for msg in choices if msg != previous]

    if not available:
        available = choices

    result = random.choice(available)
    LAST_MESSAGE[command] = result

    return result
