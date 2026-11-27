"""Amazon Canada Web Scraper — educational example.

Scrapes product titles/prices from a search results page and saves them to CSV.
Respect Amazon's Terms of Use and robots.txt; for production data use the
official Product Advertising API instead.
"""
import csv
import sys

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError as e:
    print(f"Missing dependency: {e}. Run: pip install -r requirements.txt")
    sys.exit(1)

# Placeholder search URL — replace the query with what you want to look up.
SEARCH_URL = "https://www.amazon.ca/s?k=laptop"
HEADERS = {  # Placeholder headers — use your own browser's User-Agent
    "User-Agent": "Mozilla/5.0 (placeholder - replace with your browser User-Agent)",
    "Accept-Language": "en-CA,en;q=0.9",
}


def scrape(url=SEARCH_URL):
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    products = []
    for item in soup.select("div[data-component-type='s-search-result']"):
        title_el = item.select_one("h2 span")
        price_el = item.select_one("span.a-price span.a-offscreen")
        if title_el:
            products.append({
                "title": title_el.get_text(strip=True),
                "price": price_el.get_text(strip=True) if price_el else "N/A",
            })
    return products


def save_csv(products, filename="products.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price"])
        writer.writeheader()
        writer.writerows(products)
    print(f"Saved {len(products)} products to {filename}")


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else SEARCH_URL
    try:
        products = scrape(url)
    except Exception as e:
        print(f"Scrape failed: {e}")
        print("Amazon may block automated requests (captcha / 503). Try again later,")
        print("check the URL, or use the official Product Advertising API.")
        return
    for p in products[:10]:
        print(f"{p['price']:>10}  {p['title']}")
    save_csv(products)


if __name__ == "__main__":
    main()
