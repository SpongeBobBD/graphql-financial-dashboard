# graphql-financial-dashboard

Side project I built to play around with GraphQL on financial data. Uses CoinGecko's public API as the data source — no signup required.

## Background

Wanted to try GraphQL on something more interesting than a todo app. The approach here is a local GraphQL schema with resolvers that back onto CoinGecko's REST API. It's a common pattern when your upstream is REST but you want a GraphQL interface on top — lets you query exactly what you need and swap the data source later without touching the query layer.

## What it does

- Fetches live quotes for BTC, ETH, BNB, and SOL (price, 24h change, market cap, volume)
- Pulls 24h hourly price history for BTC
- Renders two charts: market snapshot and a historical line chart
- Saves output to `outputs/`

## Setup

```bash
git clone https://github.com/your-username/graphql-financial-dashboard.git
cd graphql-financial-dashboard
pip install -r requirements.txt
python main.py
```

Python 3.9+ recommended.

## Project structure

```
.
├── src/
│   ├── client.py       # GraphQL resolvers backed by CoinGecko REST
│   ├── queries.py      # GraphQL query strings
│   ├── models.py       # AssetQuote, PricePoint dataclasses
│   └── visualizer.py   # matplotlib chart rendering
├── outputs/            # generated charts (gitignored)
├── main.py
└── requirements.txt
```

## Data source

[CoinGecko](https://www.coingecko.com/en/api) — free public API, no auth needed for the endpoints used here. Rate limit is 30 calls/min on the free tier.

## Notes

- `outputs/` is gitignored so generated images stay local.
- If you hit a 429, wait a minute — CoinGecko rate limits unauthenticated requests.
- The retry logic in `client.py` uses exponential backoff with three attempts before raising.