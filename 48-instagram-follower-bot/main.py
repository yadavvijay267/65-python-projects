"""
Instagram Follower Bot - DEMO / DRY-RUN ONLY.
DEMO_MODE is True by default: no login is attempted and nobody is followed.
The program only prints the actions the course version would take.
"""
import os
import time
import random
from dotenv import load_dotenv

load_dotenv()
DEMO_MODE = True

USERNAME = os.getenv("INSTAGRAM_USERNAME", "your_username")
PASSWORD = os.getenv("INSTAGRAM_PASSWORD", "your_password")
SIMILAR_ACCOUNT = os.getenv("SIMILAR_ACCOUNT", "chefsteps")


class InstaFollower:
    def __init__(self):
        self.driver = None  # Created only in the (unused by default) live outline.
        self.username = USERNAME
        self.similar_account = SIMILAR_ACCOUNT

    def login(self):
        print(f"[DEMO] WOULD log in to Instagram as {self.username} (password from .env, never printed)")
        print("[DEMO] WOULD dismiss 'Save login info' and 'Turn on notifications' prompts")

    def find_followers(self):
        print(f"[DEMO] WOULD open instagram.com/{self.similar_account}, click its followers count,")
        print("[DEMO] and scroll the followers popup to load follower usernames")
        return ["demo_user_1", "demo_user_2", "demo_user_3"]

    def follow(self, followers):
        for user in followers:
            delay = random.randint(2, 5)
            print(f"[DEMO] WOULD follow {user} (after a {delay}s pause) - no action taken")
            time.sleep(0.1)

    def run(self):
        if DEMO_MODE:
            print("=" * 60)
            print("DEMO MODE - no browser, no login, no follows will happen.")
            self.login()
            followers = self.find_followers()
            self.follow(followers)
            print("Demo finished. Nothing was sent to Instagram.")
            print("=" * 60)
        else:
            print("WARNING: live automation can get your Instagram account banned.")
            print("Live mode is intentionally not implemented in this copy;")
            print("study the demo steps and follow accounts manually instead.")


def main():
    bot = InstaFollower()
    bot.run()


if __name__ == "__main__":
    main()
