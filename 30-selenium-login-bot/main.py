"""
Selenium Login Bot - course-style educational script.
Opens a practice login page and logs in with placeholder credentials from .env.
Use only on practice / test pages or sites you own.
"""
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

LOGIN_URL = os.environ.get("LOGIN_URL", "https://the-internet.herokuapp.com/login")
USERNAME = os.environ.get("PRACTICE_USERNAME", "tomsmith")
PASSWORD = os.environ.get("PRACTICE_PASSWORD", "SuperSecretPassword!")
CHROMEDRIVER_PATH = os.environ.get("CHROMEDRIVER_PATH", "")

def main():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    if CHROMEDRIVER_PATH:
        driver = webdriver.Chrome(service=Service(CHROMEDRIVER_PATH), options=options)
    else:
        driver = webdriver.Chrome(options=options)
    try:
        driver.get(LOGIN_URL)
        time.sleep(1)
        # The practice site the-internet.herokuapp.com uses id="username" / id="password"
        username_input = driver.find_element(By.ID, "username")
        password_input = driver.find_element(By.ID, "password")
        username_input.send_keys(USERNAME)
        password_input.send_keys(PASSWORD)
        password_input.send_keys(Keys.ENTER)
        # Alternative explicit button click:
        # driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(2)
        print(f"Current URL after login attempt: {driver.current_url}")
        print(f"Page title: {driver.title}")
    finally:
        # Comment out the next line if you want to inspect the browser manually.
        driver.quit()

if __name__ == "__main__":
    main()
