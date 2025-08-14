from playwright.async_api import async_playwright
import asyncio

async def main():
    async with async_playwright() as p:
        # Launch Chromium with your existing profile
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=r"C:\Users\santm\AppData\Local\Google\Chrome\User Data\Profile 1",
            headless=False  # run in visible mode to look human
        )
        
        page = await browser.new_page()
        await page.goto("https://www.boat-lifestyle.com/")
        
        # Optional: wait for manual interaction or just load
        await asyncio.sleep(10)
        
        # You can now do scraping/navigation with this page
        # Example: print page title
        title = await page.title()
        print("Page title:", title)
        
        await browser.close()

asyncio.run(main())
