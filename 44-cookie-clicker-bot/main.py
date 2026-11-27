import time
from selenium import webdriver
from selenium.webdriver.common.by import By

GAME_URL = "https://orteil.dashnet.org/experiments/cookie/"


def main():
    driver = webdriver.Chrome()
    driver.get(GAME_URL)
    time.sleep(3)
    cookie = driver.find_element(By.ID, "cookie")
    store_items = driver.find_elements(By.CSS_SELECTOR, "#store div")
    item_ids = [item.get_attribute("id") for item in store_items if item.get_attribute("id")]

    timeout = time.time() + 5
    run_end = time.time() + 60 * 5  # 5-minute run, as in the course

    while True:
        cookie.click()
        if time.time() > timeout:
            money_el = driver.find_element(By.ID, "money")
            cookie_count = int(money_el.text.replace(",", ""))
            all_prices = driver.find_elements(By.CSS_SELECTOR, "#store b")
            item_prices = []
            for price_el in all_prices:
                text = price_el.text
                if text != "":
                    cost = int(text.split("-")[1].strip().replace(",", ""))
                    item_prices.append(cost)
            affordable = {}
            for idx, cost in enumerate(item_prices):
                if cookie_count >= cost and idx < len(item_ids):
                    affordable[cost] = item_ids[idx]
            if affordable:
                most_expensive = max(affordable)
                print(f"Buying: {affordable[most_expensive]} for {most_expensive}")
                driver.find_element(By.ID, affordable[most_expensive]).click()
            timeout = time.time() + 5
        if time.time() > run_end:
            try:
                cps = driver.find_element(By.ID, "cps").text
                print(f"Final result - cookies per second: {cps}")
            except Exception:
                print("Run finished.")
            break
    driver.quit()


if __name__ == "__main__":
    main()
