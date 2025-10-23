import hashlib
import threading
from diskcache import Cache

CACHE_DIR = "./agent_cache"
CACHE_TTL = 60 * 60 * 24  # 24 hours

# Shared disk cache and lock
cache = Cache(CACHE_DIR)
cache_lock = threading.Lock()

def _cache_key(prefix: str, payload: str) -> str:
    """Generate a stable SHA256 cache key for any payload."""
    h = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return f"{prefix}:{h}"
