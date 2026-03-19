import os
from src.client import GraphQLClient, APIError
from src.visualizer import plot_snapshot, plot_history

os.makedirs("outputs", exist_ok=True)


def main():
    client = GraphQLClient()

    print("resolving assets query...")
    try:
        quotes = client.resolve_assets()
        for q in quotes:
            print(f"{q.symbol:<4}  ${q.current_price:>12,.2f}  {q.change_pct:+.2f}%")
        plot_snapshot(quotes)
    except APIError as e:
        print(f"assets query failed: {e}")
        return

    print("\nresolving priceHistory query (BTC, 24h)...")
    try:
        points = client.resolve_price_history("BTC", days=1)
        print(f"{len(points)} data points")
        plot_history(points, "BTC")
    except APIError as e:
        print(f"price history query failed: {e}")


if __name__ == "__main__":
    main()