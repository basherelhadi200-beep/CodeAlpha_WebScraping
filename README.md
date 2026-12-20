# CodeAlpha Data Analytics Internship - Task 1: Web Scraping

## Overview
This project scrapes book data from [Books to Scrape](https://books.toscrape.com), a website built for practicing web scraping, and saves it as a clean dataset (CSV) ready for analysis.

## Result
**1,000 books** collected from all 50 catalogue pages, each with its category.

Sample of the dataset (first 5 rows of `books_dataset.csv`):

| title | price_gbp | rating | in_stock | category |
|-------|-----------|--------|----------|----------|
| A Light in the Attic | 51.77 | 3 | True | Poetry |
| Tipping the Velvet | 53.74 | 1 | True | Historical Fiction |
| Soumission | 50.10 | 1 | True | Fiction |
| Sharp Objects | 47.82 | 4 | True | Mystery |
| Sapiens: A Brief History of Humankind | 54.23 | 5 | True | History |

## Dataset
`books_dataset.csv` columns:

| Column | Description |
|--------|-------------|
| `title` | Book title |
| `price_gbp` | Price in British pounds (numeric) |
| `rating` | Star rating from 1 to 5 |
| `in_stock` | `True` if the book is available |
| `url` | Link to the book's page |
| `category` | Book category (e.g. Poetry, Mystery, History) |

## How It Works
1. Loops through all 50 catalogue pages using `requests`.
2. Parses the HTML with `BeautifulSoup` and extracts the fields of every book.
3. Converts the price to a number and the star rating from text (e.g. "Three") to an integer.
4. Opens each book's own page to read its category.
5. Saves everything to `books_dataset.csv` using `pandas`.

A short delay between requests is used to avoid overloading the server.

## Tools Used
- Python 3
- requests
- BeautifulSoup4
- pandas

## How to Run
```bash
pip install requests beautifulsoup4 pandas
python books_scraper.py
```
Set `FETCH_CATEGORY = False` in the script for a faster run without categories.

## Next Steps
This dataset is used in the next tasks:
- Task 2: Exploratory Data Analysis (EDA)
- Task 3: Data Visualization (dashboard)

---
Built as part of the CodeAlpha Data Analytics Internship.
