# Telegram Website Notification Bot

A Python + Shell based Telegram notification bot that monitors a website for new posts and automatically sends updates to a Telegram channel with:

- Movie/Post Title
- Thumbnail
- Post Link
- Download Buttons
- Quality Links

---

# Features

✅ Auto website monitoring  
✅ Telegram channel notifications  
✅ Thumbnail extraction  
✅ Download button extraction  
✅ Cloudflare bypass support  
✅ Duplicate prevention system  
✅ Auto restart shell script  
✅ WordPress compatible  
✅ Search-based architecture ready  
✅ Fast scraping with BeautifulSoup + cloudscraper

---

# Project Structure

```bash
project/
│
├── bot.py
├── scraper.py
├── config.py
├── sent.json
├── run.sh
└── requirements.txt

Technologies Used
Purpose	Technology
Programming Language	Python
Automation	Shell Script
Telegram Framework	Pyrogram
HTML Parsing	BeautifulSoup
Cloudflare Bypass	cloudscraper
Parser Engine	lxml
Installation
Clone Project
git clone YOUR_REPO_URL
cd project
Install Requirements
pip install -r requirements.txt
requirements.txt
requests
beautifulsoup4
pyrogram
cloudscraper
lxml
Telegram Bot Setup
Create Bot

Open Telegram and create a bot using BotFather.

Get:

BOT_TOKEN
Get Telegram API ID & HASH

Open:

https://my.telegram.org

Get:

API_ID
API_HASH
Add Bot To Channel
Create Telegram channel
Add bot as admin
Enable:
Post Messages
Configuration
config.py
API_ID = 123456

API_HASH = "YOUR_API_HASH"

BOT_TOKEN = "YOUR_BOT_TOKEN"

CHANNEL_ID = "@yourchannelusername"

SITE = "https://example.com"
sent.json

Create file:

[]

This stores already sent posts.

Run Bot
python bot.py
Auto Restart Script
run.sh
#!/bin/bash

while true
do
   python3 bot.py
   sleep 5
done

Run:

chmod +x run.sh
./run.sh
Workflow
Website
   ↓
Scraper
   ↓
New Post Detection
   ↓
Thumbnail + Links Extraction
   ↓
Telegram Notification
Notification Example
🎬 Movie Title

🔗 Post Link

Buttons:

480p
720p
1080p
Scraper Architecture
scraper.py Handles
Homepage scraping
Post parsing
Thumbnail extraction
Download link extraction
bot.py Handles
Telegram connection
Notifications
Inline buttons
Duplicate prevention
Cloudflare Support

This project uses:

cloudscraper.create_scraper()

to bypass basic Cloudflare protections.

Supported Site Types

✅ WordPress sites
✅ Static HTML sites
⚠️ AJAX sites
⚠️ Heavy JavaScript sites

Future Improvements
Search command
Multi-site support
Database caching
Async scraping
Webhook mode
Admin panel
FastAPI backend
Redis queue
Auto shortener bypass
Inline search
Recommended Hosting
Platform	Recommended
Ubuntu VPS	✅
Railway	✅
Render	✅
Windows VPS	✅
Recommended Stack
Python
Pyrogram
BeautifulSoup
Cloudscraper
Linux VPS
Shell Automation
Security Notes
Never expose API_HASH
Never expose BOT_TOKEN
Use environment variables in production
Add rate limiting if public
License

Educational & Automation Project
