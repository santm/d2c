# scraper_agent.py
import asyncio
import csv
from playwright.async_api import async_playwright

BRANDS = [
    {
        "name": "Sleepy Owl Coffee",
        "url": "https://sleepyowl.co/collections/all",
        "category": "coffee"
    },
    {
        "name": "boAt Lifestyle",
        "url": "https://www.boat-lifestyle.com/collections/all",
        "category": "electronics"
    }
]

OUTPUT_CSV = "data/products.csv"

async def scrape_brand(brand, page):
    print(f"Scraping {brand['name']}...")
    await page.goto(brand["url"])
    await page.wait_for_timeout(3000)  # wait for JS to load

    products = []

    # Sleepy Owl selector example
    if "sleepyowl" in brand["url"]:
        items = await page.query_selector_all(".product-grid-item")
        for item in items:
            name = await item.query_selector_eval(".product-title", "el => el.innerText")  
            price = await item.query_selector_eval(".money", "el => el.innerText")
            image_url = await item.query_selector_eval("img", "el => el.src")
            url = await item.query_selector_eval("a", "el => el.href")
            products.append({
                "brand": brand["name"],
                "category": brand["category"],
                "name": name,
                "price": price,
                "image_url": image_url,
                "url": url
            })

    # boAt selector example
    if "boat-lifestyle" in brand["url"]:
        items = await page.query_selector_all(".grid-product__content")  # adjust if needed
        for item in items:
            try:
                name = await item.query_selector_eval(".product-title", "el => el.innerText")
                price = await item.query_selector_eval(".price-item--regular", "el => el.innerText")
                image_url = await item.query_selector_eval("img", "el => el.src")
                url = await item.query_selector_eval("a", "el => el.href")
                products.append({
                    "brand": brand["name"],
                    "category": brand["category"],
                    "name": name,
                    "price": price,
                    "image_url": image_url,
                    "url": url
                })
            except Exception as e:
                continue

    print(f"Scraped {len(products)} products")
    return products

async def main():
    all_products = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        for brand in BRANDS:
            products = await scrape_brand(brand, page)
            all_products.extend(products)
        await browser.close()

    # Save to CSV
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["brand","category","name","price","image_url","url"])
        writer.writeheader()
        writer.writerows(all_products)
    print(f"All products saved → {OUTPUT_CSV}")

if __name__ == "__main__":
    asyncio.run(main())
