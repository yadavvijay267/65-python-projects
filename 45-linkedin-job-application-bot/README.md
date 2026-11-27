# LinkedIn Job Application Bot

**DEMO / DRY-RUN ONLY by default.** This project shows the structure and logic of the course's Selenium Easy Apply bot, but in its default mode it only prints what it *would* do. It does not log in, open live applications, or submit anything.

## Warning
Running automation live against LinkedIn violates LinkedIn's terms and **can get your account restricted or permanently banned**. Keep `DEMO_MODE = True`. Review and submit applications manually in your own browser.

## What It Does
- With `DEMO_MODE = True` (default): prints the planned steps - open the job search, log in, scan listings for Easy Apply, fill the phone number, step through and submit.
- The Selenium login/search code is included in `live_run()` for study, but it is not executed in demo mode and intentionally stops before submitting.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. (Optional, for study) Copy `.env.example` to `.env` with placeholder values.
3. Run: `python main.py` and read the dry-run plan.

## Requirements
- Python 3.8+, Google Chrome (only if studying the Selenium code)
- Packages in `requirements.txt`: selenium, python-dotenv

## Keys Needed
- Placeholders only: `LINKEDIN_EMAIL`, `LINKEDIN_PASSWORD`, `PHONE_NUMBER` in `.env`. Never commit a real `.env`.
