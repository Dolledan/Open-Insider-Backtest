import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from helper import get_entries

# --- Configuration ---
SKIP_DUPLICATES = True        # Skip duplicate tickers in input
DAYS_PAST = 50                # Days before filing/trade to display
DAYS_POST = 365               # Days after filing/trade to display


def plot_insider_trade(ticker, filing_date, trade_date, trade_type, days_past=10, days_post=10):
    """
    Plot stock price around insider trade and filing date with shaded areas.

    Parameters:
        ticker: Stock symbol
        filing_date: Filing date as string "YYYY-MM-DD HH:MM:SS"
        trade_date: Trade date as string "YYYY-MM-DD"
        trade_type: Type of insider trade (e.g., Buy/Sell)
        days_past: Days before the earliest date to include
        days_post: Days after the latest date to include
    """
    try:
        filing_dt = datetime.strptime(filing_date, "%Y-%m-%d %H:%M:%S")
        trade_dt = datetime.strptime(trade_date, "%Y-%m-%d")
    except ValueError:
        print(f"Invalid dates: {filing_date}, {trade_date}")
        return

    start_dt = min(filing_dt, trade_dt) - timedelta(days=days_past)
    end_dt = max(filing_dt, trade_dt) + timedelta(days=days_post)

    # Download historical price data
    stock = yf.download(
        ticker,
        start=start_dt.strftime("%Y-%m-%d"),
        end=end_dt.strftime("%Y-%m-%d"),
        auto_adjust=True,
        progress=False
    )

    if stock.empty:
        print(f"No stock data for {ticker} in selected range.")
        return

    # --- Plotting ---
    plt.figure(figsize=(12, 6))
    plt.plot(stock.index, stock["Close"], label="Close Price", color="black")

    # Shaded regions
    plt.axvspan(start_dt, min(filing_dt, trade_dt), color='gray', alpha=0.2, label="Before Filing/Trade")
    plt.axvspan(min(filing_dt, trade_dt), max(filing_dt, trade_dt), color='blue', alpha=0.2, label="Between Filing & Trade")
    plt.axvspan(max(filing_dt, trade_dt), end_dt, color='green', alpha=0.2, label="After Filing/Trade")

    # Vertical lines for key events
    plt.axvline(filing_dt, color='blue', linestyle='--', label="Filing Date")
    plt.axvline(trade_dt, color='red', linestyle='--', label="Trade Date")

    # Labels & layout
    plt.title(f"{ticker} ({trade_type})")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def plot_entries(entries):
    """
    Plot all entries from the list using plot_insider_trade().
    """
    for entry in entries:
        plot_insider_trade(
            ticker=entry["Ticker"],
            filing_date=entry["Filing Date"],
            trade_date=entry["Trade Date"],
            trade_type=entry["Trade Type"],
            days_past=DAYS_PAST,
            days_post=DAYS_POST
        )


if __name__ == "__main__":
    entries = get_entries(SKIP_DUPLICATES)
    plot_entries(entries)
