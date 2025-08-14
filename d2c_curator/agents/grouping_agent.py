import pandas as pd
import os

class GroupingAgent:
    def __init__(self, config):
        self.config = config

    def run(self, csv_path):
        df = pd.read_csv(csv_path)
        grouped_posts = []

        for category, group in df.groupby("category"):
            group = group.sample(frac=1).reset_index(drop=True)  # Shuffle
            for i in range(0, len(group), self.config["products_per_post"]):
                chunk = group.iloc[i:i+self.config["products_per_post"]]
                if len(chunk) == self.config["products_per_post"]:
                    grouped_posts.append({
                        "category": category,
                        "products": chunk.to_dict(orient="records")
                    })

        grouped_path = os.path.join(self.config["output_dir"], "grouped_posts.json")
        import json
        with open(grouped_path, "w") as f:
            json.dump(grouped_posts, f, indent=2)
        print(f"Grouped into {len(grouped_posts)} posts → {grouped_path}")
        return grouped_path
