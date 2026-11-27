# Instagram Follower Bot

**DEMO / DRY-RUN ONLY.** This project keeps the course's `InstaFollower` class structure - login, find the followers of a similar account, then a follow loop - but in demo mode it performs no login and follows nobody. It only prints the intended actions (using demo usernames).

## Warning
Running automation live against Instagram violates Instagram's terms and **can get your account banned**. There is no live mode in this copy; follow accounts manually in the app instead.

## What It Does
- `login()` - prints the login and prompt-dismissal steps it would take.
- `find_followers()` - prints how it would open the similar account's followers list and scroll it, and returns demo usernames.
- `follow()` - prints a "would follow" line with a randomised pause for each demo username.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. (Optional) Copy `.env.example` to `.env` with placeholder values and a `SIMILAR_ACCOUNT` to study.
3. Run: `python main.py` and read the dry-run output.

## Requirements
- Python 3.8+
- Packages in `requirements.txt`: selenium, python-dotenv (Selenium is listed because the full course version uses it; the demo itself needs no browser)

## Keys Needed
- Placeholders only: `INSTAGRAM_USERNAME`, `INSTAGRAM_PASSWORD`, `SIMILAR_ACCOUNT` in `.env`. Never commit a real `.env`.
