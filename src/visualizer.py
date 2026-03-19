import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd

from src.models import AssetQuote, PricePoint

OUTPUT_DIR = "outputs"
DARK_BG = "#0d1117"
PANEL_BG = "#161b22"
BORDER = "#30363d"
GRID = "#21262d"
BLUE = "#58a6ff"
GREEN = "#2ecc71"
RED = "#e74c3c"
TEXT = "white"
SUBTEXT = "#8b949e"


def _apply_dark(ax):
    ax.set_facecolor(PANEL_BG)
    ax.tick_params(colors=TEXT)
    ax.spines[:].set_color(BORDER)
    ax.xaxis.label.set_color(TEXT)
    ax.yaxis.label.set_color(TEXT)
    ax.title.set_color(TEXT)


def plot_snapshot(quotes: list, filename="snapshot.png"):
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.patch.set_facecolor(DARK_BG)
    for ax in axes:
        _apply_dark(ax)

    # ── left: individual price charts per asset ──
    symbols = [q.symbol for q in quotes]
    prices = [q.current_price for q in quotes]
    changes = [q.change_pct for q in quotes]
    colors = [GREEN if c >= 0 else RED for c in changes]

    bars = axes[0].bar(symbols, prices, color=colors, width=0.5, edgecolor=BORDER)
    axes[0].set_title("Current Price (USD)", fontsize=13, pad=12)
    axes[0].set_ylabel("Price (USD)")
    axes[0].set_yscale("log")
    axes[0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    for bar, price in zip(bars, prices):
        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() * 1.05,
            f"${price:,.2f}",
            ha="center", va="bottom", color=TEXT, fontsize=9,
        )

    # ── right: 24h change ──
    bars2 = axes[1].bar(symbols, changes, color=colors, width=0.5, edgecolor=BORDER)
    axes[1].set_title("24h Change (%)", fontsize=13, pad=12)
    axes[1].set_ylabel("Change (%)")
    axes[1].axhline(0, color=SUBTEXT, linewidth=0.8, linestyle="--")
    for bar, chg in zip(bars2, changes):
        offset = 0.05 if chg >= 0 else -0.3
        axes[1].text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + offset,
            f"{chg:+.2f}%",
            ha="center", va="bottom", color=TEXT, fontsize=9,
        )

    fig.suptitle("Crypto Market Snapshot", fontsize=15, color=TEXT, y=1.02)
    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, filename)
    plt.savefig(path, dpi=150, bbox_inches="tight", facecolor=DARK_BG)
    plt.close()
    print(f"saved → {path}")


def plot_history(points: list, symbol: str, filename=None):
    if not points:
        print(f"no data for {symbol}")
        return

    df = pd.DataFrame({"time": [p.timestamp for p in points], "value": [p.value for p in points]})
    df = df.sort_values("time")

    fig, ax = plt.subplots(figsize=(12, 5))
    fig.patch.set_facecolor(DARK_BG)
    _apply_dark(ax)

    ax.plot(df["time"], df["value"], color=BLUE, linewidth=2)
    ax.fill_between(df["time"], df["value"], df["value"].min(), alpha=0.12, color=BLUE)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=3))
    plt.xticks(rotation=45, color=TEXT)
    plt.yticks(color=TEXT)
    ax.set_title(f"{symbol} — 24h Price History (USD)", fontsize=13, pad=12)
    ax.set_xlabel("Time (UTC)")
    ax.set_ylabel("Price (USD)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.grid(axis="y", color=GRID, linewidth=0.7)

    fname = filename or f"history_{symbol.lower()}.png"
    path = os.path.join(OUTPUT_DIR, fname)
    plt.savefig(path, dpi=150, bbox_inches="tight", facecolor=DARK_BG)
    plt.close()
    print(f"saved → {path}")