# config.py

import os
import random
from collections import deque

# -----------------------------------
# 🔐 SECURITY (DO NOT HARDCODE)
# -----------------------------------
USERNAME = "Your user name "
PASSWORD = "Password "

if not USERNAME or not PASSWORD:
    raise ValueError("Set IG_USERNAME and IG_PASSWORD as environment variables")

# -----------------------------------
# ⚙️ SYSTEM CONFIG
# -----------------------------------
DAILY_UPLOAD_LIMIT = 2
MIN_GAP_MINUTES = 45

# -----------------------------------
# 🎯 HIGH-QUALITY KEYWORDS (REFINED)
# -----------------------------------

ANIME_KEYWORDS = [
    "anime edit cinematic 4k", "anime edit smooth transitions",
    "anime edit color grading", "high quality anime edit reels",
    "naruto cinematic edit 4k", "naruto vs sasuke smooth edit",
    "itachi uchiha cinematic edit", "gojo aesthetic edit 4k",
    "gojo vs sukuna cinematic edit", "eren yeager dark edit cinematic",
    "attack on titan epic edit 4k", "levi ackerman savage edit",
    "demon slayer cinematic edit 4k", "tanjiro fire breathing edit",
    "rengoku emotional cinematic edit", "zenitsu lightning edit 4k",
    "mikey tokyo revengers dark edit"
]

MOTIVATION_KEYWORDS = [
    "success mindset cinematic edit", "discipline motivation cinematic edit",
    "hard work motivational edit 4k", "never give up cinematic reel",
    "grind mindset dark edit", "self improvement cinematic edit",
    "focus mindset reel edit", "dream big motivation cinematic",
    "rich mindset motivation edit", "entrepreneur cinematic edit",
    "winner mindset motivational reel", "no excuses cinematic edit",
    "pain to power motivation edit"
]

GYM_KEYWORDS = [
    "gym cinematic edit 4k", "body transformation cinematic edit",
    "fitness transformation reel", "workout aesthetic cinematic edit",
    "bodybuilding motivation edit", "muscle growth cinematic edit",
    "abs workout aesthetic reel", "strength training cinematic edit",
    "beast mode gym cinematic", "no pain no gain edit cinematic",
    "fitness lifestyle reel edit", "hardcore workout cinematic edit"
]

AESTHETIC_KEYWORDS = [
    "cinematic aesthetic edit 4k", "dark aesthetic cinematic reel",
    "slow motion aesthetic edit", "moody cinematic edit reel",
    "film look color graded edit", "cinematic transitions reel",
    "viral aesthetic edit 4k", "high quality cinematic reels",
    "loop satisfying cinematic edit"
]

VIRAL_KEYWORDS = [
    "viral cinematic edit reels", "trending edit high quality",
    "top cinematic edits trending", "best reel edits compilation",
    "insane cinematic edit trending", "mind blowing edit reel",
    "loop video satisfying cinematic"
]

# -----------------------------------
# 🧠 KEYWORD ENGINE (WEIGHTED + MEMORY)
# -----------------------------------

RECENT_KEYWORDS = deque(maxlen=15)

POOLS = [
    (ANIME_KEYWORDS, 0.4),
    (MOTIVATION_KEYWORDS, 0.2),
    (GYM_KEYWORDS, 0.2),
    (AESTHETIC_KEYWORDS, 0.1),
    (VIRAL_KEYWORDS, 0.1),
]


def weighted_choice(pools):
    r = random.random()
    cumulative = 0

    for pool, weight in pools:
        cumulative += weight
        if r <= cumulative:
            return pool

    return pools[-1][0]


def get_keyword():
    # try to avoid repetition
    for _ in range(15):
        pool = weighted_choice(POOLS)
        keyword = random.choice(pool)

        if keyword not in RECENT_KEYWORDS:
            RECENT_KEYWORDS.append(keyword)
            return keyword

    # fallback
    keyword = random.choice(random.choice([p[0] for p in POOLS]))
    RECENT_KEYWORDS.append(keyword)
    return keyword