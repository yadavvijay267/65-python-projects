# Amazon Canada Web Scraper

An educational scraper that fetches an Amazon.ca search results page with requests, parses product titles and prices with BeautifulSoup, prints the first results, and saves them all to `products.csv`.

## How to Run

```bash
pip install -r requirements.txt
python3 main.py
# or pass your own search URL:
python3 main.py "https://www.amazon.ca/s?k=headphones"
```

## Important Notes

- The search URL and the `User-Agent` header in `main.py` are **placeholders** — replace them with your own search and your browser's User-Agent.
- Amazon's Terms of Use restrict automated scraping and its `robots.txt` disallows many paths. Use this only for learning, keep request rates low, expect occasional captcha/503 blocks, and prefer Amazon's official Product Advertising API for any real project.
- Prices and page markup change often; the CSS selectors may need updating.

## Requirements

Python 3.8+, requests and beautifulsoup4 (see requirements.txt).
