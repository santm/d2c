import csv
from pathlib import Path

class GroupingAgent:
    def __init__(self, input_file="data/products_clean.csv", output_file="data/products_grouped.csv"):
        self.input_file = Path(input_file)
        self.output_file = Path(output_file)

    def run(self):
        rows = []
        with open(self.input_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["group"] = self.assign_group(row["name"])
                rows.append(row)

        fieldnames = list(rows[0].keys())
        with open(self.output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        print(f"✅ Grouping complete → {self.output_file}")
        return self.output_file

    def assign_group(self, name: str) -> str:
        """Mock grouping logic — simple keyword match."""
        n = name.lower()

        if "mug" in n or "tumbler" in n or "frother" in n:
            return "Accessories"
        if "instant" in n or "premix" in n:
            return "Instant Coffee"
        if "cold brew" in n or "iced" in n:
            return "Cold Brew"
        if "dark roast" in n or "french vanilla" in n or "hazelnut" in n:
            return "Flavoured Coffee"
        if "beans" in n or "filter" in n:
            return "Ground Coffee"

        return "Other"
