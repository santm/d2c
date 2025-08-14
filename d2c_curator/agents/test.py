from ollama import run

prompt = """
You are a web scraper assistant.
Extract product info from the HTML snippet below.
Return JSON with keys: name, price, image_url, url, brand.
HTML snippet: <html> ... </html>
Brand: boat-lifestyle
"""

result = run("phi3", prompt)
print(result)
