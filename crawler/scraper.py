import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

products = []

#get data directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)
OUTPUT_FILE = os.path.join(DATA_DIR, "raw_products.csv")

#to scrape first 5 pages
for page in range(1, 6):  
    url = BASE_URL.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select("article.product_pod")

    print(f"Scraping page {page}, books found: {len(books)}")

    for book in books:
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text.replace("£", "")
        rating = book.p["class"][1]

        products.append({
            "product_name": title,
            "price": price,
            "rating": rating,
            "category": "Books"
        })

    time.sleep(1)

df = pd.DataFrame(products)
df.to_csv(OUTPUT_FILE, index=False)

print("Scraping complete Succesfully and Saved to:", OUTPUT_FILE)
