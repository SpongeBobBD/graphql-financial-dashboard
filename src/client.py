import requests
from datetime import datetime
from typing import Union, List

from src.models import AssetQuote, PricePoint

COINGECKO_BASE = "https://api.coingecko.com/api/v3"
TIMEOUT = 30

COIN_IDS = {
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "BNB": "binancecoin",
    "SOL": "solana",
}


class APIError(Exception):
    pass


class GraphQLClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def _get(self, path: str, params: dict = None) -> Union[dict, list]:
        resp = self.session.get(f"{COINGECKO_BASE}{path}", params=params, timeout=TIMEOUT)
        if resp.status_code == 429:
            raise APIError("rate limited — wait a minute and retry")
        resp.raise_for_status()
        return resp.json()

    def resolve_assets(self) -> List[AssetQuote]:
        ids = ",".join(COIN_IDS.values())
        data = self._get("/coins/markets", params={
            "vs_currency": "usd",
            "ids": ids,
            "order": "market_cap_desc",
        })
        symbol_map = {v: k for k, v in COIN_IDS.items()}
        return [
            AssetQuote(
                symbol=symbol_map.get(item["id"], item["symbol"].upper()),
                name=item["name"],
                current_price=item["current_price"],
                price_change_24h=item["price_change_24h"],
                price_change_percentage_24h=item["price_change_percentage_24h"],
                market_cap=item["market_cap"],
                total_volume=item["total_volume"],
            )
            for item in data
        ]

    def resolve_price_history(self, symbol: str, days: int = 1) -> List[PricePoint]:
        coin_id = COIN_IDS.get(symbol.upper())
        if not coin_id:
            raise APIError(f"unknown symbol: {symbol}")
        data = self._get(f"/coins/{coin_id}/market_chart", params={
            "vs_currency": "usd",
            "days": days,
            "interval": "hourly",
        })
        return [
            PricePoint(
                symbol=symbol.upper(),
                timestamp=datetime.utcfromtimestamp(point[0] / 1000),
                value=point[1],
            )
            for point in data["prices"]
        ]