# Automated Birthday Wisher

Checks a CSV of birthdays every run and emails a random birthday letter to anyone whose birthday is today.

## What It Does
- Reads `birthdays.csv` with pandas and matches today's month/day.
- Picks one of `letter_templates/letter_1.txt`, `letter_2.txt`, or `letter_3.txt` at random and replaces `[NAME]` with the person's name.
- Sends the email with `smtplib` (STARTTLS). Includes the course's weekday handling (`datetime.weekday()`) as a reference for scheduling variants.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in the values below.
3. Edit `birthdays.csv` with real names, emails, and birth dates.
4. Run it daily (manually, via cron, Task Scheduler, or a host such as PythonAnywhere):
   ```bash
   python main.py
   ```

## Required .env Values
- `MY_EMAIL` — the sender email address
- `MY_PASSWORD` — the sender's app password (for Gmail, create an App Password; do not use your normal password)
- `SMTP_HOST` — e.g. `smtp.gmail.com`
- `SMTP_PORT` — e.g. `587`

Never commit your real `.env` file.

## Requirements
- Python 3.8+
- pandas, python-dotenv (see requirements.txt)
