# Cookie Clicker Bot

A Selenium bot that plays the classic Cookie Clicker game automatically.

## What It Does
- Opens the Cookie Clicker game page in Chrome.
- Clicks the big cookie in a loop.
- Every 5 seconds it checks the store, works out which upgrades it can afford, and buys the most expensive affordable one.
- Runs for 5 minutes, then prints the cookies-per-second result and closes the browser.

## How to Run
1. Install Google Chrome and the requirements: `pip install -r requirements.txt` (Selenium 4 downloads the matching ChromeDriver automatically).
2. Run: `python main.py`
3. Watch the browser play by itself. Do not interact with that window while it runs.

## Requirements
- Python 3.8+, Google Chrome
- Package in `requirements.txt`: selenium
- No accounts or credentials are needed.
