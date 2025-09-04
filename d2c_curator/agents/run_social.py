import os
import csv
import requests
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

OUTPUT_DIR = "stories"
ASSETS_DIR = "assets"
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)

# Instagram story size
WIDTH, HEIGHT = 1080, 1920

CATCHLINES = [
    "Wake up to bold flavor ☕",
    "Smooth, rich, unforgettable",
    "Perfect for coffee lovers ❤️",
    "Brew happiness in every sip",
    "Your daily dose of joy"
]

# Pick 5 must-try products
MUST_TRY = [
    "Xpresso: Instant Coffee",
    "Premix Coffee",
    "Cold Brew",
    "French Vanilla",
    "hazelnut"
]

def download_image(url, filename):
    """Download and cache image"""
    if not url or not url.startswith("http"):
        print(f"⚠️ Skipping invalid image URL: {url}")
        return None

    path = os.path.join(ASSETS_DIR, filename)
    if not os.path.exists(path):
        try:
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            img = Image.open(BytesIO(resp.content))
            # Convert to RGB (handles PNG with alpha)
            if img.mode == "RGBA":
                bg = Image.new("RGB", img.size, (255, 255, 255))
                bg.paste(img, mask=img.split()[3])  # paste with alpha
                img = bg
            img.save(path)  # preserve format automatically by extension
        except Exception as e:
            print(f"⚠️ Could not download {url}: {e}")
            return None
    return path

def create_story(product, idx):
    name, price, image_url = product["name"], product["price"], product["image_url"]
    tagline = CATCHLINES[idx % len(CATCHLINES)]

    # Load product image
    img_path = download_image(image_url, f"product_{idx}.png")
    if not img_path:
        return

    bg = Image.open(img_path).convert("RGB")
    bg = bg.resize((WIDTH, HEIGHT), Image.LANCZOS)

    # Add gradient overlay
    overlay = Image.new("RGBA", bg.size, (0, 0, 0, 100))
    bg = Image.alpha_composite(bg.convert("RGBA"), overlay)

    draw = ImageDraw.Draw(bg)

    # Load fonts (fallback to default)
    try:
        font_title = ImageFont.truetype("arial.ttf", 80)
        font_sub = ImageFont.truetype("arial.ttf", 50)
        font_small = ImageFont.truetype("arial.ttf", 40)
    except:
        font_title = font_sub = font_small = ImageFont.load_default()

    # Texts
    draw.text((50, 100), "Sleepy Owl Coffee", font=font_sub, fill="white")
    draw.text((50, 400), f"Must-Try: {name}", font=font_title, fill="white")
    if price:
        draw.text((50, 550), f"Price: {price}", font=font_sub, fill="white")
    draw.text((50, HEIGHT - 200), tagline, font=font_small, fill="white")

    out_path = os.path.join(OUTPUT_DIR, f"story_{idx+1}.png")
    bg.save(out_path)
    print(f"✅ Saved {out_path}")

def main():
    with open("data/products_clean.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        products = [row for row in reader]

    selected = [p for p in products if any(mt.lower() in p["name"].lower() for mt in MUST_TRY)]

    for idx, product in enumerate(selected[:5]):
        create_story(product, idx)

    print("🎉 All stories created in 'stories/' folder")

if __name__ == "__main__":
    main()
