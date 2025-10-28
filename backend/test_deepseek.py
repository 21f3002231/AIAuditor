from src.scraper import scrape_website
from src.sop_parser import combine_rules_and_sops
from src.deepseek_integration import send_to_deepseek

# Sample website
url = "https://docs.crawl4ai.com/"
website_text = scrape_website(url)

# Sample rules and SOP (no PDF needed for test)
manual_rules = "Rule 1: Always validate data.\nRule 2: Report discrepancies immediately."
sop_text = ""  # empty for now
combined = combine_rules_and_sops(manual_rules, sop_text)

# Send to DeepSeek (placeholder)
report = send_to_deepseek(website_text, combined)
print(report)
