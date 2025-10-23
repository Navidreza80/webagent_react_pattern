import requests
from bs4 import BeautifulSoup
from config.settings import FETCH_TIMEOUT

class WebFetcher:
    def fetch_page_text(self, url, max_chars=2000):
        try:
            r = requests.get(url, timeout=FETCH_TIMEOUT, headers={"User-Agent": "Mozilla/5.0"})
            soup = BeautifulSoup(r.text, "html.parser")
            text = " ".join(t.strip() for t in soup.stripped_strings)
            return text[:max_chars]
        except Exception:
            return ""
