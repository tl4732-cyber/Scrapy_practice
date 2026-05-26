# Scrapy_practice

# Book Data Scraper

A beginner web scraping project built with **Python**, **Scrapy**, and **MongoDB**.

This project scrapes book listing data from a practice website and stores the extracted information for further analysis.

It was built as part of learning:

- Web scraping fundamentals
- Scrapy spiders and selectors
- Data pipelines
- MongoDB integration
- Git/GitHub project workflow

---

## Features

- Scrapes book data from web pages
- Extracts:
  - Book title
  - Price
  - Availability
  - Rating
- Stores scraped data in MongoDB
- Organized Scrapy project structure

---

## Tech Stack

- **Python 3**
- **Scrapy**
- **MongoDB**
- **PyMongo**
- **Git / GitHub**

---

## Project Structure

```plaintext
book-data-scraper/
│
├── scraper/
│   ├── spiders/
│   ├── items.py
│   ├── pipelines.py
│   ├── settings.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/book-data-scraper.git
cd book-data-scraper
```

Create and activate a virtual environment:

**Mac/Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Scraper

Start the spider:

```bash
scrapy crawl books
```

---

## Learning Goals

This project was created to practice:

- Building Scrapy spiders
- Parsing HTML with CSS/XPath selectors
- Exporting structured data
- Connecting Python applications to MongoDB
- Managing Python projects with Git

---

## Future Improvements

Possible next steps:

- Add pagination support
- Export data to CSV / JSON
- Track price changes over time
- Scrape multiple categories
- Deploy scraper automation

---

## Acknowledgments

Built while following and adapting concepts from the Real Python Scrapy tutorial:

https://realpython.com/web-scraping-with-scrapy-and-mongodb/

---

## Author

Built as a first web scraping practice project while learning backend engineering and data scraping with Python.
