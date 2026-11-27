"""
Tinder Swiping Bot - DEMO / DRY-RUN ONLY.
DEMO_MODE is True by default: no login is attempted and no swipes happen.
The program only prints the actions the course version would take.
"""
import os
import time
from dotenv import load_dotenv

load_dotenv()
DEMO_MODE = True

FB_EMAIL = os.getenv("FB_EMAIL", "your_facebook_email@example.com")
FB_PASSWORD = os.getenv("FB_PASSWORD", "your_facebook_password")
SWIPES = 20


def demo_run():
    print("=" * 60)
    print("DEMO MODE - no browser, no login, no swipes will happen.")
    steps = [
        "Open https://tinder.com in Chrome",
        "Click Log in, then 'Log in with Facebook' (opens a popup window)",
        f"Switch to the Facebook window and log in as {FB_EMAIL} (password from .env, never printed)",
        "Switch back to the Tinder window",
        "Accept the location prompt ('Allow') and dismiss notifications ('I decline' / 'Not interested')",
        f"Repeat {SWIPES} times: wait 2 seconds, send RIGHT ARROW (like); if a match popup appears, dismiss it",
    ]
    for i, s in enumerate(steps, 1):
        print(f"  {i}. {s}")
    print("Demo finished. Nothing was sent to Tinder or Facebook.")
    print("=" * 60)


def live_run():
    # Standard course Selenium outline, for study only. Not run by default.
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.get("https://tinder.com")
    time.sleep(3)
    print("Login outline loaded. Stopping intentionally before any login or swipe.")
    driver.quit()


def main():
    if DEMO_MODE:
        demo_run()
    else:
        print("WARNING: live automation can get your Tinder/Facebook account banned.")
        live_run()


if __name__ == "__main__":
    main()
