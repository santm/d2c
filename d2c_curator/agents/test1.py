import asyncio
import random
import time
from playwright.async_api import async_playwright

PROFILE_DIR = r"C:\Users\santm\AppData\Local\Google\Chrome\User Data\Profile 1"
START_URL = "https://www.boat-lifestyle.com/"
OUTPUT_HTML = "boat_rendered.html"

async def human_scroll(page, steps=10, pause=1.0):
    # scrolls gradually to bottom
    for _ in range(steps):
        await page.mouse.wheel(0, random.randint(600, 1200))
        await page.wait_for_timeout(pause * 1000)
    # force scroll to bottom
    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    await page.wait_for_timeout(2000)

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=False
        )
        page = await browser.new_page()
        await page.goto(START_URL, timeout=60000)
        await page.wait_for_load_state("networkidle")
        
        # scroll to load lazy content
        await human_scroll(page, steps=15, pause=0.8)

        # Give time for JS-rendered prices to appear
        await asyncio.sleep(3)

        html = await page.content()

        # Save rendered DOM
        with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
            f.write(html)
        
        print(f"✅ Saved rendered HTML to {OUTPUT_HTML} — open in a text editor and search for '/products/' and '₹' or '.99'")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
