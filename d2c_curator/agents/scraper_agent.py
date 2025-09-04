import requests
from bs4 import BeautifulSoup
import csv
from pathlib import Path

class ScraperAgent:
    def __init__(self, brand="Sleepy Owl Coffee", category="coffee",
                 url="https://sleepyowl.co/collections/all",
                 out_file="data/products.csv"):
        self.brand = brand
        self.category = category
        self.url = url
        self.out_file = Path(out_file)
        self.out_file.parent.mkdir(parents=True, exist_ok=True)

    def fetch_soup(self, url):
        r = requests.get(url, timeout=10)
        return BeautifulSoup(r.text, "html.parser")

    def run(self):
        print(f"Scraping {self.brand}...")

        soup = self.fetch_soup(self.url)
        products = []

        # STEP 1: grab all product links
        product_links = []
        for a in soup.select("a[href*='/products/']"):
            href = a.get("href")
            if href and href.startswith("/products/"):
                product_links.append("https://sleepyowl.co" + href.split("?")[0])
        product_links = list(set(product_links))  # dedupe

        # STEP 2: visit each product page
        for link in product_links:
            try:
                psoup = self.fetch_soup(link)

                # product name
                name = ""
                meta_title = psoup.select_one("meta[property='og:title']")
                if meta_title:
                    name = meta_title["content"]

                # product image
                image_url = ""
                meta_img = psoup.select_one("meta[property='og:image']")
                if meta_img:
                    image_url = meta_img["content"]

                # product price (try Shopify JSON if available)
                price = ""
                meta_price = psoup.select_one("meta[property='product:price:amount']")
                if meta_price:
                    price = meta_price["content"]

                products.append({
                    "brand": self.brand,
                    "category": self.category,
                    "name": name,
                    "price": price,
                    "image_url": image_url,
                    "url": link
                })
            except Exception as e:
                print(f"⚠️ Failed to scrape {link}: {e}")

        # STEP 3: write to CSV
        fieldnames = ["brand","category","name","price","image_url","url"]
        with open(self.out_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(products)

        print(f"Scraped {len(products)} products")
        print(f"All products saved → {self.out_file}")
        return self.out_file
