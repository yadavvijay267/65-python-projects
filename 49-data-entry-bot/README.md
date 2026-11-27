# Data Entry Bot

## What It Does
Automates rental data entry in two halves, as in the course project:
1. **Scrape** — BeautifulSoup scrapes rental listings (address, price, link) from a research page (Zillow-style markup in the course).
2. **Fill** — Selenium opens a Google Form and fills one response per listing.

The form-filling step is **placeholder / dry-run by default** (`DRY_RUN=true`): it prints what it would submit instead of opening a browser or submitting anything.

## How to Run
```bash
pip install -r requirements.txt
cp .env.example .env   # edit URLs in .env
python main.py
```
To run for real, set `DRY_RUN=false` in `.env`, put your real Google Form URL in `GOOGLE_FORM_URL`, and make sure Chrome + ChromeDriver (via Selenium Manager) are available. The form is expected to have three short-answer fields in order: address, price, link.

## Requirements
Python 3.10+, packages in `requirements.txt`: requests, beautifulsoup4, selenium, python-dotenv.

## Configuration (.env)
- `RESEARCH_URL` — listings page to scrape
- `GOOGLE_FORM_URL` — Google Form to fill
- `DRY_RUN` — `true` (default, safe) or `false`
