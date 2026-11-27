import os, time
from dotenv import load_dotenv
load_dotenv()
try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    requests=None; BeautifulSoup=None

RESEARCH_URL=os.getenv("RESEARCH_URL","https://example.com/rentals")
GOOGLE_FORM_URL=os.getenv("GOOGLE_FORM_URL","https://docs.google.com/forms/d/e/PLACEHOLDER/viewform")
DRY_RUN=os.getenv("DRY_RUN","true").lower()=="true"

def scrape_listings(url=RESEARCH_URL):
    """Scrape rental listings: address, price, link. Course uses Zillow-like page."""
    if requests is None:
        return []
    headers={"User-Agent":"Mozilla/5.0","Accept-Language":"en-US"}
    try:
        r=requests.get(url, headers=headers, timeout=15); r.raise_for_status()
    except Exception as e:
        print(f"Could not fetch {url}: {e}"); return []
    soup=BeautifulSoup(r.text,"html.parser")
    links=[a.get("href") for a in soup.select("a.list-card-link, a[href*='/homedetails/']")]
    prices=[el.get_text().strip() for el in soup.select(".list-card-price, span[data-test='property-card-price']")]
    addresses=[el.get_text().strip() for el in soup.select("address.list-card-addr, address[data-test='property-card-addr']")]
    listings=[]
    for i, link in enumerate(links):
        listings.append({"address": addresses[i] if i < len(addresses) else "Unknown",
                         "price": prices[i] if i < len(prices) else "Unknown",
                         "link": link if link and link.startswith("http") else url.rstrip("/")+"/"+(link or "").lstrip("/")})
    return listings

def fill_form(listing, dry_run=DRY_RUN):
    """Fill Google Form via Selenium. Placeholder/dry-run by default."""
    if dry_run:
        print(f"[DRY-RUN] Would submit: {listing} to {GOOGLE_FORM_URL}"); return True
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    driver=webdriver.Chrome()
    try:
        driver.get(GOOGLE_FORM_URL); time.sleep(2)
        inputs=driver.find_elements(By.CSS_SELECTOR,"input[type='text']")
        # Course form order: address, price, link
        for field, value in zip(inputs, [listing["address"], listing["price"], listing["link"]]):
            field.send_keys(value)
        submit=driver.find_element(By.XPATH,"//span[text()='Submit']")
        submit.click(); time.sleep(1); return True
    finally:
        driver.quit()

def main():
    print(f"Scraping: {RESEARCH_URL}  Dry-run: {DRY_RUN}")
    listings=scrape_listings()
    if not listings:
        print("No listings parsed (placeholder page). Using 1 sample listing to demo dry-run:")
        listings=[{"address":"123 Sample St, San Francisco, CA","price":"$2,500/mo","link":RESEARCH_URL}]
    for l in listings: fill_form(l)
    print(f"Done: {len(listings)} listing(s) processed.")

if __name__=="__main__": main()
