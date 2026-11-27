import random
import requests

PROXY_API = (
    "https://api.proxyscrape.com/v2/"
    "?request=displayproxies&protocol=socks4"
    "&timeout=100000&country=all&ssl=all&anonymity=all"
)


def load_proxies() -> list[str]:
    """Fetch fresh SOCKS4 proxy list from ProxyScrape."""
    try:
        r = requests.get(PROXY_API, timeout=15)
        if r.status_code == 200:
            return [p.strip() for p in r.text.splitlines() if p.strip()]
    except requests.RequestException:
        pass
    return []


class ProxyPool:
    def __init__(self):
        self._pool: list[str] = []

    def load(self) -> int:
        """Load proxies into the pool, returns count."""
        self._pool = load_proxies()
        return len(self._pool)

    def get(self) -> dict | None:
        """Return a random proxy dict or None if pool is empty."""
        if self._pool:
            return {"http": f"socks4://{random.choice(self._pool)}"}
        return None

    @property
    def count(self) -> int:
        return len(self._pool)
