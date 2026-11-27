# Internet Speed Twitter Complaint Bot

Measures your internet speed and drafts a complaint post to your provider when the speed is below what you pay for.

## What It Does
- `InternetSpeedTwitterBot.get_internet_speed()` opens speedtest.net with Selenium, runs the test, and reads the download/upload speeds.
- If either speed is below the promised plan in `.env`, it builds the classic course complaint message.
- **The posting step is DRY-RUN by default** (`DRY_RUN = True`): it prints the complaint message instead of posting anything to Twitter/X.

## How to Run
1. Install Google Chrome and the requirements: `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and set your promised speeds and provider handle (credentials are placeholders).
3. Run: `python main.py`. The speed test takes about a minute.

## Requirements
- Python 3.8+, Google Chrome
- Packages in `requirements.txt`: selenium, python-dotenv

## Keys Needed
- `PROMISED_DOWN`, `PROMISED_UP`, `ISP_HANDLE`, plus placeholder `TWITTER_EMAIL` / `TWITTER_PASSWORD` in `.env`.

## Warning
Automated posting can violate X/Twitter automation rules and can get an account suspended. Keep `DRY_RUN = True` and post the message manually if you want to send it.
