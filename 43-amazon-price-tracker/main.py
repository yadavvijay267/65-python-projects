import os
import smtplib
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

# Replace with the Amazon product URL you want to track.
PRODUCT_URL = "https://www.amazon.com/dp/EXAMPLE-PRODUCT-ID"
BUY_PRICE = 200.00  # Alert when the price drops below this amount (USD)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}


def get_price(url):
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")
    title_el = soup.find(id="productTitle")
    title = title_el.get_text().strip() if title_el else "Amazon product"
    price_el = soup.find(class_="a-offscreen")
    if price_el is None:
        raise ValueError("Price element not found - Amazon may have blocked the request or changed its layout.")
    price_text = price_el.get_text().replace("$", "").replace(",", "").strip()
    return title, float(price_text)


def send_mail(title, price, url):
    sender = os.getenv("SMTP_EMAIL")
    password = os.getenv("SMTP_PASSWORD")
    receiver = os.getenv("ALERT_EMAIL", sender)
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    if not sender or sender == "your_email@example.com":
        print("SMTP credentials not set in .env - printing alert instead:")
        print(f"Price alert: {title} is now ${price} - {url}")
        return
    message = f"Subject: Amazon Price Alert!\n\n{title} is now ${price}.\nBuy it here: {url}".encode("utf-8")
    with smtplib.SMTP(smtp_server, smtp_port) as connection:
        connection.starttls()
        connection.login(user=sender, password=password)
        connection.sendmail(from_addr=sender, to_addrs=receiver, msg=message)
    print("Alert email sent.")


def main():
    print("Checking price...")
    try:
        title, price = get_price(PRODUCT_URL)
    except Exception as exc:
        print(f"Could not check price: {exc}")
        return
    print(f"{title}\nCurrent price: ${price}")
    if price < BUY_PRICE:
        print(f"Price is below your target of ${BUY_PRICE}!")
        send_mail(title, price, PRODUCT_URL)
    else:
        print(f"Still above your target of ${BUY_PRICE}. No alert sent.")


if __name__ == "__main__":
    main()
