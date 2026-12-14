import requests
from bs4 import BeautifulSoup

SOURCE_URL = "https://www.scrapethissite.com/pages/simple/"


def scrape_countries(limit=20):
    """Scrape the first `limit` countries from the source page."""
    response = requests.get(SOURCE_URL, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    countries = []

    for block in soup.select("div.country")[:limit]:
        countries.append({
            "country_name": block.select_one("h3.country-name").get_text(strip=True),
            "capital": block.select_one("span.country-capital").get_text(strip=True),
            "population": int(block.select_one("span.country-population").get_text(strip=True)),
            "area": float(block.select_one("span.country-area").get_text(strip=True)),
        })

    return countries


if __name__ == "__main__":
    for country in scrape_countries():
        print(country)
