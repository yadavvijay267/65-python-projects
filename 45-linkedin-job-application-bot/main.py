"""
LinkedIn Job Application Bot - DEMO / DRY-RUN ONLY.
DEMO_MODE is True by default: the program prints what it WOULD do and
never logs in, never opens a live application and never submits anything.
Only set DEMO_MODE = False in your own copy if you fully understand that
automating LinkedIn can get your account restricted or banned.
"""
import os
import time
from dotenv import load_dotenv

load_dotenv()
DEMO_MODE = True  # Keep True for safe dry-run behaviour.

ACCOUNT_EMAIL = os.getenv("LINKEDIN_EMAIL", "your_email@example.com")
ACCOUNT_PASSWORD = os.getenv("LINKEDIN_PASSWORD", "your_password")
PHONE = os.getenv("PHONE_NUMBER", "your_phone_number")
SEARCH_URL = ("https://www.linkedin.com/jobs/search/?f_LF=f_AL&"
              "keywords=python%20developer&location=London")


def planned_actions():
    return [
        f"Open Chrome and go to {SEARCH_URL}",
        f"Log in as {ACCOUNT_EMAIL} (password read from .env, never printed)",
        "Wait for the job listings to load",
        "For each listing: open it and look for an 'Easy Apply' button",
        "Click Easy Apply, fill phone number, step through Next / Review",
        "Submit the application, close the modal, move to the next listing",
    ]


def demo_run():
    print("=" * 60)
    print("DEMO MODE - no browser will open, no login, no applications.")
    print("The bot WOULD perform these steps:")
    for i, step in enumerate(planned_actions(), 1):
        print(f"  {i}. {step}")
    print("Demo finished. Nothing was sent to LinkedIn.")
    print("=" * 60)


def live_run():
    # Standard course Selenium structure, kept for study. Not run by default.
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
    driver = webdriver.Chrome()
    driver.get(SEARCH_URL)
    sign_in = driver.find_element(By.LINK_TEXT, "Sign in")
    sign_in.click()
    time.sleep(2)
    driver.find_element(By.ID, "username").send_keys(ACCOUNT_EMAIL)
    pw = driver.find_element(By.ID, "password")
    pw.send_keys(ACCOUNT_PASSWORD)
    pw.send_keys(Keys.ENTER)
    time.sleep(3)
    print("Logged in. In the full course version the script then iterates")
    print("job listings, clicks Easy Apply and steps through the modal.")
    print("Stopping here intentionally - review each application manually.")
    driver.quit()


def main():
    if DEMO_MODE:
        demo_run()
    else:
        print("WARNING: DEMO_MODE is False. Live automation can get your")
        print("LinkedIn account restricted or banned. Proceed manually only.")
        live_run()


if __name__ == "__main__":
    main()
