# d2c_curator/agents/grouping_agent.py
import json
import pandas as pd

class GroupingAgent:
    def __init__(self, config):
        self.config = config

    def run(self, csv_path):
        print("=== GroupingAgent: Grouping products ===")
        df = pd.read_csv(csv_path)
        
        # For now, group everything under brand-category
        grouped = {}
        for _, row in df.iterrows():
            key = f"{row['brand']} - {row['category']}"
            grouped.setdefault(key, []).append({
                "name": row["name"],
                "price": row["price"],
                "url": row["url"],
                "image_url": row["image_url"]
            })

        grouped_path = self.config["grouped_output"]
        with open(grouped_path, "w", encoding="utf-8") as f:
            json.dump(grouped, f, indent=2, ensure_ascii=False)

        print(f"✅ Grouped data saved to {grouped_path}")
        return grouped_path
