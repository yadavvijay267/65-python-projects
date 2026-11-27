# ISS Overhead Notifier

Emails you when the International Space Station is overhead and it is dark enough to see it.

## What It Does
- Gets the current ISS position from the Open Notify API (`http://api.open-notify.org/iss-now.json`).
- Checks whether the ISS is within ±5 degrees of your latitude/longitude.
- Gets today's sunrise/sunset from `https://api.sunrise-sunset.org/json` and checks whether it is currently dark.
- If both are true, sends an email notification with `smtplib`. The check repeats every 60 seconds.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in the values below.
3. Run:
   ```bash
   python main.py
   ```

## Required .env Values
- `MY_EMAIL` — sender and recipient email address
- `MY_PASSWORD` — app password for that email account
- `MY_LAT` — your latitude, e.g. `28.613900`
- `MY_LONG` — your longitude, e.g. `77.209000`
- `SMTP_HOST` — e.g. `smtp.gmail.com`

No API key is needed for the ISS or sunrise/sunset APIs used here. Never commit your real `.env`.

## Requirements
- Python 3.8+
- requests, python-dotenv (see requirements.txt)
- Internet connection
