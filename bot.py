import json
import time

from pyrogram import Client
from pyrogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

from config import *

from scraper import (
    get_latest_posts,
    extract_download_links
)

app = Client(
    "movie_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)


def load_sent():

    try:

        with open(
            "sent.json",
            "r"
        ) as f:

            return json.load(f)

    except:

        return []


def save_sent(data):

    with open(
        "sent.json",
        "w"
    ) as f:

        json.dump(data, f)


sent_posts = load_sent()

print("Bot Started...")


with app:

    while True:

        try:

            posts = get_latest_posts()

            print(posts)

            for post in posts:

                post_id = str(
                    post["id"]
                )

                if post_id in sent_posts:
                    continue

                downloads = extract_download_links(
                    post["link"]
                )

                buttons = []

                for d in downloads:

                    buttons.append([
                        InlineKeyboardButton(
                            d["text"],
                            url=d["url"]
                        )
                    ])

                caption = f"""
🎬 {post['title']}

🔗 {post['link']}
"""

                try:

                    if post["image"]:

                        app.send_photo(
                            CHANNEL_ID,
                            photo=post["image"],
                            caption=caption,
                            reply_markup=InlineKeyboardMarkup(buttons)
                        )

                    else:

                        app.send_message(
                            CHANNEL_ID,
                            caption,
                            reply_markup=InlineKeyboardMarkup(buttons)
                        )

                    print(
                        "Sent:",
                        post["title"]
                    )

                    sent_posts.append(
                        post_id
                    )

                    save_sent(
                        sent_posts
                    )

                except Exception as e:

                    print(
                        "Telegram Error:",
                        e
                    )

                time.sleep(5)

        except Exception as e:

            print(
                "Main Error:",
                e
            )

        time.sleep(60)