"""Amazon Keyword Suggestions Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_amazon_keyword_suggestion import AmazonKeywordSuggestion

client = AmazonKeywordSuggestion()  # reads SCRAPIER_API_KEY

result = client.keyword_suggestion("usb-c")
for phrase in result["suggestions"]:
    print(phrase)
