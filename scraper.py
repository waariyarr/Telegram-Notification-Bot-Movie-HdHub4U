import cloudscraper

from bs4 import BeautifulSoup

from config import *

scraper = cloudscraper.create_scraper(
    browser={
        "browser": "chrome",
        "platform": "windows",
        "mobile": False
    }
)


def get_latest_posts():

    try:

        html = scraper.get(SITE).text

        soup = BeautifulSoup(
            html,
            "lxml"
        )

        posts = []

        items = soup.find_all("a", href=True)

        added = set()

        for item in items:

            href = item.get("href")

            img = item.find("img")

            if not img:
                continue

            if not href:
                continue

            if href in added:
                continue

            if SITE not in href:
                continue

            title = (
                img.get("alt")
                or img.get("title")
                or ""
            )

            if not title:
                continue

            image = (
                img.get("src")
                or img.get("data-src")
                or ""
            )

            posts.append({
                "id": href,
                "title": title.strip(),
                "link": href,
                "image": image
            })

            added.add(href)

        return posts[:10]

    except Exception as e:

        print(
            "Home Error:",
            e
        )

        return []


def extract_download_links(post_url):

    try:

        html = scraper.get(
            post_url
        ).text

        soup = BeautifulSoup(
            html,
            "lxml"
        )

        links = []

        for a in soup.find_all(
            "a",
            href=True
        ):

            href = a["href"]

            text = a.get_text(
                strip=True
            )

            if any(
                x in href.lower()
                for x in [
                    "hubdrive",
                    "drive",
                    "download",
                    "hubcloud",
                    "gdflix",
                    "pixeldrain"
                ]
            ):

                if not text:
                    text = "Download"

                links.append({
                    "text": text[:30],
                    "url": href
                })

        return links[:5]

    except Exception as e:

        print(
            "Download Error:",
            e
        )

        return []