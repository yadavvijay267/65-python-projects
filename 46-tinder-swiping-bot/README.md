# Tinder Swiping Bot

**DEMO / DRY-RUN ONLY by default.** This project shows the structure of the course's Selenium swiping bot, but in its default mode it performs no login and no swipes - it only prints the intended actions.

## Warning
Running automation live against Tinder (or automating a Facebook login) violates platform terms and **can get your account banned**. Keep `DEMO_MODE = True`.

## What It Does
- With `DEMO_MODE = True` (default): prints the planned flow - open Tinder, log in with Facebook in the popup window, accept/dismiss the prompts, then swipe right with pauses and dismiss match popups.
- The Selenium outline is included for study in `live_run()`, but it stops before any login or swipe and is not executed in demo mode.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. (Optional, for study) Copy `.env.example` to `.env` with placeholder values.
3. Run: `python main.py` and read the dry-run plan.

## Requirements
- Python 3.8+, Google Chrome (only if studying the Selenium code)
- Packages in `requirements.txt`: selenium, python-dotenv

## Keys Needed
- Placeholders only: `FB_EMAIL`, `FB_PASSWORD` in `.env`. Never commit a real `.env`.
