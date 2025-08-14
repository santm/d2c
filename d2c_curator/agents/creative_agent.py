import json
import random

class CreativeAgent:
    def __init__(self, config):
        self.config = config

    def generate_caption(self, category, products):
        names = [p["name"] for p in products]
        caption = f"✨ Top {len(products)} {category.title()} Picks This Week! ✨\n"
        caption += "\n".join([f"• {n}" for n in names])
        caption += "\n\n#D2CIndia #ShopSmart #Trending"
        return caption

    def run(self, grouped_path):
        with open(grouped_path) as f:
            posts = json.load(f)

        for post in posts:
            post["caption"] = self.generate_caption(post["category"], post["products"])

        with open(grouped_path, "w") as f:
            json.dump(posts, f, indent=2)
        print(f"Added captions to {len(posts)} posts")
        return grouped_path
