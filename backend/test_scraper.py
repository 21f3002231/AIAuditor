from src.scraper import scrape_website

url = "https://docs.crawl4ai.com/"
text = scrape_website(url)
print(text[:500])  # print first 500 characters
