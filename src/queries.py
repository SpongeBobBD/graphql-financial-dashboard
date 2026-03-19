ASSET_QUOTE = """
query {
  assets {
    symbol
    name
    current_price
    price_change_24h
    price_change_percentage_24h
    market_cap
    total_volume
  }
}
"""

PRICE_HISTORY = """
query {
  priceHistory(symbol: "bitcoin") {
    timestamp
    price
  }
}
"""