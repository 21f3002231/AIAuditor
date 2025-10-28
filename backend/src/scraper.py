import requests
from bs4 import BeautifulSoup

def scrape_website(url):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/122.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Referer": "https://google.com",
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"[Error] Failed to scrape {url}: {e}")
        return ""

    soup = BeautifulSoup(response.text, "html.parser")
    text = ' '.join(s.strip() for s in soup.stripped_strings)

    print(f"✅ Successfully scraped {url} (length: {len(text)} chars)")
    return text
