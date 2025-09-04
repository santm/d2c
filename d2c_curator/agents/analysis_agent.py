# agents/analysis_agent.py
import csv
from collections import defaultdict
from pathlib import Path

class AnalysisAgent:
    def __init__(self, input_file="data/products_grouped.csv", output_file="data/products_analysis.csv"):
        self.input_file = Path(input_file)
        self.output_file = Path(output_file)

    def run(self):
        print(f"🔎 Starting analysis with input: {self.input_file}")

        if not self.input_file.exists():
            print(f"❌ Input file not found: {self.input_file.resolve()}")
            return None

        categories = defaultdict(list)

        with open(self.input_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cat = row.get("category", "unknown").strip().lower()
                price = self._parse_price(row.get("price", ""))
                categories[cat].append(price)

        if not categories:
            print("⚠️ No categories found in input file!")
            return None

        # Do some summary stats
        analysis_rows = []
        for cat, prices in categories.items():
            prices_clean = [p for p in prices if p is not None]
            avg_price = round(sum(prices_clean)/len(prices_clean), 2) if prices_clean else "N/A"
            min_price = min(prices_clean) if prices_clean else "N/A"
            max_price = max(prices_clean) if prices_clean else "N/A"
            analysis_rows.append({
                "category": cat,
                "num_products": len(prices),
                "avg_price": avg_price,
                "min_price": min_price,
                "max_price": max_price
            })

        # Save analysis file
        with open(self.output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["category", "num_products", "avg_price", "min_price", "max_price"])
            writer.writeheader()
            writer.writerows(analysis_rows)

        print(f"✅ Analysis complete → {self.output_file}")
        self._preview()

        return str(self.output_file)

    def _parse_price(self, price_str):
        if not price_str:
            return None
        digits = "".join(c for c in price_str if (c.isdigit() or c == "."))
        try:
            return float(digits)
        except:
            return None

    def _preview(self, n=5):
        try:
            with open(self.output_file, newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                rows = list(reader)
                print("📊 Preview of analysis file:")
                for row in rows[:n]:
                    print(row)
        except Exception as e:
            print(f"⚠️ Could not preview output: {e}")


if __name__ == "__main__":
    AnalysisAgent().run()
