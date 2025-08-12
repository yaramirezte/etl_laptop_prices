# 🖥️ ETL - Web Scraping Product Data

This project is a simple ETL (Extract, Transform, Load) pipeline that scrapes product data from a website.

## 🚀 What It Does
- **Extract:** Product data is scraped using BeautifulSoup (title, price, rating).
- **Transform:** Price and rating are cleaned and standardized.
- **Load:** The data is saved as a CSV file in the `data/` folder.

## 🧰 Tools Used
- Python
- requests
- BeautifulSoup
- pandas

## 📁 Output Example

| title                  | price | rating | scraped_at           |
|------------------------|-------|--------|-----------------------|
| The Grand Design       | 13.76 | 5      | 2025-08-07T12:45:00Z  |
| A Light in the Attic   | 51.77 | 3      | 2025-08-07T12:45:00Z  |

## ✅ To Run
```bash
pip install -r requirements.txt
python etl_laptops.py