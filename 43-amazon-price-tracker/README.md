# Amazon Price Tracker

Checks an Amazon product price and emails you when it drops below your target.

## What It Does
- Fetches a product page with Requests and parses the title and price with BeautifulSoup.
- Compares the price with `BUY_PRICE` in `main.py`.
- If the price is below the target, sends an email alert over SMTP. Without SMTP credentials in `.env`, it prints the alert instead.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Edit `PRODUCT_URL` and `BUY_PRICE` at the top of `main.py`.
3. Copy `.env.example` to `.env` and fill in the keys below (for Gmail use an App Password, not your normal password).
4. Run: `python main.py`. Run it on a schedule (cron / Task Scheduler) to track continuously.

## Requirements
- Python 3.8+
- Packages in `requirements.txt`: requests, beautifulsoup4, python-dotenv

## Keys Needed
- `SMTP_EMAIL`, `SMTP_PASSWORD`, `ALERT_EMAIL`, and optionally `SMTP_SERVER` / `SMTP_PORT`

## Notes
- Amazon may block scrapers, show CAPTCHAs, or change its page layout, so a check can fail even with a correct URL. The request headers in `main.py` are placeholders - use a realistic User-Agent from your own browser if requests are blocked.
