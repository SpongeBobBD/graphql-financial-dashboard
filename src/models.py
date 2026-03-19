from dataclasses import dataclass
from datetime import datetime


@dataclass
class AssetQuote:
    symbol: str
    name: str
    current_price: float
    price_change_24h: float
    price_change_percentage_24h: float
    market_cap: float
    total_volume: float

    @property
    def change_pct(self) -> float:
        return self.price_change_percentage_24h


@dataclass
class PricePoint:
    symbol: str
    timestamp: datetime
    value: float