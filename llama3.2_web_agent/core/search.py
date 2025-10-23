from ddgs import DDGS
from config.settings import MAX_SEARCH_RESULTS
from core.utils import _cache_key, cache, cache_lock

class DuckDuckGoSearch:
    def search(self, query):
        key = _cache_key('ddg', query)
        with cache_lock:
            cached = cache.get(key)
            if cached: return cached

        results = []
        with DDGS() as search:
            raw = list(search.text(query, max_results=MAX_SEARCH_RESULTS))
            for r in raw:
                results.append({
                    "title": r.get("title", ""),
                    "href": r.get("href", ""),
                    "body": r.get("body", "")
                })

        with cache_lock:
            cache.set(key, results)
        return results
