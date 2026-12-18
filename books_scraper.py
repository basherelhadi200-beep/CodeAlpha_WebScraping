"""
CodeAlpha Data Analytics Internship - Task 1: Web Scraping
Scrapes all books from https://books.toscrape.com (a practice site made for scraping)
and saves them to books_dataset.csv

Install first:  pip install requests beautifulsoup4 pandas
Run:            python books_scraper.py
"""

import time
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
SITE_ROOT = "https://books.toscrape.com/catalogue/"
DELAY = 0.5               # seconds between requests (be polite to the server)
FETCH_CATEGORY = True     # True = also open each book page to get its category (slower, ~5-8 min)

RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0 (CodeAlpha internship learning project)"})


def get_soup(url):
    """Download a page and return a BeautifulSoup object."""
    response = session.get(url, timeout=20)
    response.encoding = "utf-8"          # fixes the weird 'Â£' characters in prices
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def get_category(book_url):
    """Open a book's own page and read its category from the breadcrumb."""
    soup = get_soup(book_url)
    breadcrumb = soup.select("ul.breadcrumb li a")
    return breadcrumb[-1].text.strip() if len(breadcrumb) >= 3 else None


def parse_book(article):
    """Extract one book's data from its <article> block."""
    link = article.h3.a
    title = link["title"]
    url = urljoin(SITE_ROOT, link["href"])

    price_text = article.select_one("p.price_color").text
    price = float(price_text.replace("£", "").replace("Â", "").strip())

    rating_word = article.select_one("p.star-rating")["class"][1]
    rating = RATING_MAP.get(rating_word)

    in_stock = "In stock" in article.select_one("p.availability").text

    return {"title": title, "price_gbp": price, "rating": rating,
            "in_stock": in_stock, "url": url}


def main():
    books = []
    page = 1

    while True:
        url = BASE_URL.format(page)
        try:
            soup = get_soup(url)
        except requests.HTTPError:
            break                         # no more pages (404) -> we are done

        articles = soup.select("article.product_pod")
        if not articles:
            break

        for article in articles:
            books.append(parse_book(article))

        print(f"Page {page}: {len(articles)} books (total {len(books)})")
        page += 1
        time.sleep(DELAY)

    if FETCH_CATEGORY:
        print("Fetching categories... this takes a few minutes.")
        for i, book in enumerate(books, start=1):
            try:
                book["category"] = get_category(book["url"])
            except Exception as e:
                book["category"] = None
                print(f"  could not get category for: {book['title']} ({e})")
            if i % 50 == 0:
                print(f"  {i}/{len(books)} done")
            time.sleep(0.3)

    df = pd.DataFrame(books)
    df.to_csv("books_dataset.csv", index=False, encoding="utf-8-sig")
    print(f"\nSaved {len(df)} books to books_dataset.csv")
    print(df.head())


if __name__ == "__main__":
    main()
