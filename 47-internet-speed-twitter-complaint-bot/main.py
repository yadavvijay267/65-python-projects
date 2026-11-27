import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By

load_dotenv()
DRY_RUN = True  # Posting step prints the complaint instead of posting it.

PROMISED_DOWN = float(os.getenv("PROMISED_DOWN", "150"))
PROMISED_UP = float(os.getenv("PROMISED_UP", "10"))
TWITTER_EMAIL = os.getenv("TWITTER_EMAIL", "your_email@example.com")
TWITTER_PASSWORD = os.getenv("TWITTER_PASSWORD", "your_password")
ISP_HANDLE = os.getenv("ISP_HANDLE", "@YourISP")


class InternetSpeedTwitterBot:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.down = 0.0
        self.up = 0.0

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        time.sleep(3)
        try:
            self.driver.find_element(By.ID, "onetrust-accept-btn-handler").click()
        except Exception:
            pass
        go = self.driver.find_element(By.CSS_SELECTOR, ".start-button a")
        go.click()
        time.sleep(60)
        self.down = float(self.driver.find_element(By.CSS_SELECTOR, ".download-speed").text)
        self.up = float(self.driver.find_element(By.CSS_SELECTOR, ".upload-speed").text)
        print(f"Download: {self.down} Mbps, Upload: {self.up} Mbps")
        return self.down, self.up

    def build_complaint(self):
        return (f"Hey {ISP_HANDLE}, why is my internet speed "
                f"{self.down}down/{self.up}up when I pay for "
                f"{PROMISED_DOWN:g}down/{PROMISED_UP:g}up?")

    def tweet_at_provider(self):
        message = self.build_complaint()
        if DRY_RUN:
            print("DRY-RUN - the following complaint WOULD be posted, nothing was posted:")
            print(message)
            return message
        # Live posting outline (course form) - only reached if DRY_RUN=False.
        self.driver.get("https://x.com/login")
        time.sleep(3)
        print("Complete login manually, compose the post with this text, and review before posting:")
        print(message)
        return message

    def close(self):
        self.driver.quit()


def main():
    bot = InternetSpeedTwitterBot()
    try:
        bot.get_internet_speed()
        if bot.down < PROMISED_DOWN or bot.up < PROMISED_UP:
            bot.tweet_at_provider()
        else:
            print("Speeds meet the promised plan - no complaint needed.")
    finally:
        bot.close()


if __name__ == "__main__":
    main()
