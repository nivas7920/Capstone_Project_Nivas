from database import CountryDatabaseManager
from scraper import scrape_countries


def main():
    db = CountryDatabaseManager()
    countries = scrape_countries(limit=20)

    inserted = 0
    for country in countries:
        if db.get_country(country["country_name"]) is None:
            db.create_country(country)
            inserted += 1

    print(f"Scraped {len(countries)} countries, inserted {inserted} new records into countries.db")


if __name__ == "__main__":
    main()
