import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

books_data = []

for page in range(1, 51):

    print(f"Scraping Page {page}...")

    url = base_url.format(page)

    response = requests.get(url)

    if response.status_code != 200:
        print(f"Page {page} not found.")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        availability = book.find(
            "p",
            class_="instock availability"
        ).text.strip()

        rating = book.p["class"][1]

        books_data.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

df = pd.DataFrame(books_data)

df.to_csv("dataset.csv", index=False)

print("\n==============================")
print("Scraping Completed Successfully!")
print("Total Books Scraped:", len(df))
print("==============================")

print(df.head())