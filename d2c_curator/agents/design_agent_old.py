import os
import json
from PIL import Image, ImageDraw, ImageFont
import requests
from io import BytesIO

class DesignAgent:
    def __init__(self, config):
        self.config = config

    def create_image(self, product, palette, idx, post_folder):
        try:
            res = requests.get(product["image_url"], timeout=10)
            img = Image.open(BytesIO(res.content)).convert("RGB")
            img = img.resize((600, 600))

            draw = ImageDraw.Draw(img)
            draw.rectangle([0, 550, 600, 600], fill=palette[0])
            draw.text((10, 560), product["name"][:30], fill=palette[2])

            img.save(os.path.join(post_folder, f"{idx+1}.jpg"))
        except Exception as e:
            print(f"Image error: {e}")

    def run(self, grouped_path):
        with open(grouped_path) as f:
            posts = json.load(f)

        for i, post in enumerate(posts):
            palette = self.config["design_palettes"].get(post["category"], ["#fff", "#000", "#000"])
            post_folder = os.path.join(self.config["output_dir"], f"post_{i+1}")
            os.makedirs(post_folder, exist_ok=True)

            for idx, product in enumerate(post["products"]):
                self.create_image(product, palette, idx, post_folder)

        print("Images generated for all posts")
        return grouped_path
