# Selenium Login Bot

A course-style Selenium script that opens a practice login page and logs in automatically.

## What It Does
Opens the login page in Chrome, finds the username and password fields, types the credentials from `.env`, submits the form, and prints the resulting URL and page title.

The default target is the public practice site `https://the-internet.herokuapp.com/login`, whose demo credentials are publicly documented for testing.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy the example env file and edit it if needed:
   ```bash
   cp .env.example .env
   ```
   Needed values in `.env`:
   - `LOGIN_URL` — the login page URL
   - `PRACTICE_USERNAME` — username for the practice site
   - `PRACTICE_PASSWORD` — password for the practice site
   - `CHROMEDRIVER_PATH` — optional; leave empty if ChromeDriver is on your PATH
3. Run:
   ```bash
   python main.py
   ```

## ChromeDriver Setup
Selenium 4 can usually manage ChromeDriver automatically. If that fails:
- Install Chrome, then download the matching ChromeDriver from https://googlechromelabs.github.io/chrome-for-testing/
- Put `chromedriver` on your PATH, or set `CHROMEDRIVER_PATH` in `.env` to its full path.

## Requirements
- Python 3.8+
- Google Chrome
- selenium, python-dotenv (see requirements.txt)

## Important
For practice and educational use only, on test pages or sites you own or have permission to automate. Do not use this to log into other people's accounts or to bypass a site's terms of service.
