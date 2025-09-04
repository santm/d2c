from PIL import Image, ImageDraw, ImageFont, ImageOps
import requests, io, os
import pandas as pd
from pathlib import Path
import re

class DesignAgent:
    def __init__(self, font_path="arial.ttf", out_dir="data/cards", size=(1080,1920)):
        self.font_path = font_path
        self.out_dir = Path(out_dir)
        self.size = size  # 1080x1920 vertical Reel
        self.out_dir.mkdir(parents=True, exist_ok=True)

    def download_image(self, url):
        try:
            r = requests.get(url, timeout=10)
            return Image.open(io.BytesIO(r.content)).convert("RGB")
        except Exception as e:
            print(f"⚠️ Failed to download {url}: {e}")
            return None

    def create_card(self, product):
        # Base canvas
        base = Image.new("RGB", self.size, (255,255,255))

        # Load fonts
        font_big = ImageFont.truetype(self.font_path, 60)
        font_small = ImageFont.truetype(self.font_path, 40)

        # Background product image (cover style)
        img = self.download_image(product.get("image_url", ""))
        if img:
            img = ImageOps.fit(img, self.size, method=Image.LANCZOS)
            base.paste(img, (0,0))

        # Overlay (bottom area for text)
        overlay_height = 350
        overlay = Image.new("RGBA", (self.size[0], overlay_height), (0,0,0,160))
        base.paste(overlay, (0, self.size[1]-overlay_height), overlay)

        # Draw text
        draw = ImageDraw.Draw(base)

        brand = str(product.get("brand", "") or "").strip()
        name = str(product.get("name", "") or "").strip()

        # Handle price safely
        raw_price = product.get("price", "")
        price = ""
        if not pd.isna(raw_price):
            price = str(raw_price).strip()

        # Text positions
        x = 50
        y = self.size[1] - overlay_height + 40

        if brand:
            draw.text((x, y), brand, fill="white", font=font_small)
            y += 70
        if name:
            draw.text((x, y), name, fill="white", font=font_big)
            y += 90
        if price:
            draw.text((x, y), f"₹{price}", fill="lightgreen", font=font_big)

        return base
    def safe_filename(self, text, max_len=20):
        """Make a product name safe to use as a file name"""
        text = str(text) if text else "product"
        text = re.sub(r'[^a-zA-Z0-9_-]', "_", text)  # replace illegal chars
        return text[:max_len]

    def run(self, grouped_csv, out_dir=None):
        if out_dir: 
            self.out_dir = Path(out_dir)
            self.out_dir.mkdir(parents=True, exist_ok=True)

        # Force CSV values to strings
        df = pd.read_csv(grouped_csv, dtype=str)

        images = []
        for i, row in df.iterrows():
            img = self.create_card(row)
            # fname = self.out_dir / f"{i:02d}_{row['name'][:15]}.jpg"
            safe_name = self.safe_filename(row.get("name", "product"))
            fname = self.out_dir / f"{i:02d}_{safe_name}.jpg"
            img.save(fname, quality=95)
            images.append(str(fname))

        print(f"✅ Generated {len(images)} images in {self.out_dir}")
        return images
