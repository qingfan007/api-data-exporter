from typing import List, Dict, Any
from ..api_client import get_json


class CoinGeckoProvider:
    """Bitcoin price in USD/EUR/GBP via CoinGecko (no key)."""

    def fetch(self) -> List[Dict[str, Any]]:
        url = "https://api.coingecko.com/api/v3/simple/price"
        params = {"ids": "bitcoin", "vs_currencies": "usd,eur,gbp"}
        data = get_json(url, params=params)
        btc = data.get("bitcoin", {})
        rows: List[Dict[str, Any]] = []
        for code in ("usd", "eur", "gbp"):
            if code in btc:
                rows.append({
                    "asset": "BTC",
                    "currency": code.upper(),
                    "rate": btc[code],
                })
        return rows
