import csv
import os
import re

class CleanerAgent:
    def __init__(self, config=None):
        self.input_path = "data/products.csv"
        self.output_path = "data/products_clean.csv"
        if config:
            self.input_path = config.get("products_path", self.input_path)
            self.output_path = config.get("clean_products_path", self.output_path)

    def clean_text(self, text):
        if not text:
            return ""
        # Remove HTML tags
        text = re.sub(r"<.*?>", "", text)
        # Remove words like 'Sale', 'Sold Out', 'save XX%'
        text = re.sub(r"\b(Sale|Sold Out|save \d+%)\b", "", text, flags=re.IGNORECASE)
        return re.sub(r"\s+", " ", text).strip()

    def clean_price(self, text):
        if not text:
            return ""
        # Remove Sale/Regular labels
        text = re.sub(r"(Sale price|Regular price|from)", "", text, flags=re.IGNORECASE)
        # Extract all numbers
        numbers = re.findall(r"\d+[,.]?\d*", text.replace(",", ""))
        return numbers[0] if numbers else ""

    def is_valid_product(self, row):
        name = row.get("name", "").lower()
        if not name or "shop" in name or "+3 more" in name:
            return False
        return True

    def run(self):
        total, cleaned = 0, 0
        with open(self.input_path, newline="", encoding="utf-8") as infile, \
             open(self.output_path, "w", newline="", encoding="utf-8") as outfile:

            reader = csv.DictReader(infile)
            writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)
            writer.writeheader()

            for row in reader:
                total += 1
                if not self.is_valid_product(row):
                    continue

                row["name"] = self.clean_text(row["name"])
                row["price"] = self.clean_price(row["price"])
                row["brand"] = self.clean_text(row["brand"])
                row["category"] = self.clean_text(row["category"])
                writer.writerow(row)
                cleaned += 1

        print(f"✅ Cleaned {cleaned}/{total} rows → {self.output_path}")

        # Show first 5 cleaned rows for sanity check
        with open(self.output_path, newline="", encoding="utf-8") as f:
            sample = [next(csv.reader(f)) for _ in range(6)]
            print("Preview of cleaned file:")
            for row in sample:
                print(row)

        return self.output_path
