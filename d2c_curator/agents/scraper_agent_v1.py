import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
import json

class ScraperAgent:
    def __init__(self, config):
        self.config = config
        os.makedirs(config["output_dir"], exist_ok=True)

    def scrape_brand(self, brand):
        print(f"Scraping {brand['name']}...")
        try:
            res = requests.get(brand["url"], timeout=10)
            soup = BeautifulSoup(res.text, "lxml")

            products = []
            for card in soup.select(".product-card, .grid-product, .product-grid-item"):
                name = card.select_one("h2, .product-title, .grid-product__title")
                price = card.select_one(".price, .product-price, .grid-product__price")
                img = card.select_one("img")

                if name and img:
                    products.append({
                        "brand": brand["name"],
                        "category": brand["category"],
                        "name": name.text.strip(),
                        "price": price.text.strip() if price else "",
                        "image_url": img.get("src") or img.get("data-src"),
                        "url": brand["url"]
                    })

            return products
        except Exception as e:
            print(f"Error scraping {brand['name']}: {e}")
            return []

    def run(self):
        all_products = []
        for brand in self.config["brand_list"]:
            all_products.extend(self.scrape_brand(brand))

        df = pd.DataFrame(all_products)
        csv_path = os.path.join(self.config["output_dir"], "products.csv")
        df.to_csv(csv_path, index=False)
        print(f"Scraped {len(df)} products → {csv_path}")
        return csv_path
