import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from helper import get_entries

# --- Configuration ---
SKIP_DUPLICATES = True        # Skip duplicate tickers in input
DAYS_PAST = 50                # Days before filing/trade to display
DAYS_POST = 365               # Days after filing/trade to display
CUSTOM_TICKER = ["SPY"]       # Optional benchmark ticker(s) (start and end date will be copied from the first entry)


# --- Data Utilities ---
def get_data(tickers, start_date, end_date):
    """Download close prices using yfinance."""
    data = yf.download(
        tickers,
        start=start_date.strftime("%Y-%m-%d"),
        end=end_date.strftime("%Y-%m-%d"),
        auto_adjust=True
    )["Close"]
    return data.to_frame() if isinstance(data, pd.Series) else data


def interpolate_data(data):
    """Reindex to daily frequency and interpolate missing values."""
    full_index = pd.date_range(start=data.index.min(), end=data.index.max(), freq='D')
    return data.reindex(full_index).interpolate(method='linear')


# --- Plotting ---
def plot_entry(entry, data, plt, all_normalized):
    """Plot a single stock entry."""
    ticker = entry["Ticker"]

    try:
        filing_dt = datetime.strptime(entry["Filing Date"], "%Y-%m-%d %H:%M:%S")
        trade_dt = datetime.strptime(entry["Trade Date"], "%Y-%m-%d")
    except ValueError:
        print(f"Skipping entry with invalid date: {entry}")
        return

    if ticker not in data.columns:
        print(f"No data for ticker: {ticker}")
        return

    series = data[ticker]
    price_window = series.loc[
        (series.index >= filing_dt - timedelta(days=DAYS_PAST)) &
        (series.index <= filing_dt + timedelta(days=DAYS_POST))
    ]

    if price_window.empty:
        print(f"No price data in range for {ticker}")
        return

    dates = price_window.index.to_numpy()
    prices = price_window.to_numpy()

    delta_days = np.abs((dates - np.datetime64(filing_dt)).astype('timedelta64[D]'))
    norm_idx = delta_days.argmin()
    norm_base = prices[norm_idx]

    if norm_base == 0 or np.isnan(norm_base):
        print(f"Skipping {ticker} due to invalid norm_base")
        return

    normalized = prices / norm_base
    rel_days = (dates - np.datetime64(filing_dt)).astype('timedelta64[D]').astype(int)
    all_normalized.append(normalized)

    # Mark trade date
    trade_delta = np.abs((dates - np.datetime64(trade_dt)).astype('timedelta64[D]'))
    trade_idx = trade_delta.argmin()
    plt.scatter(rel_days[trade_idx], normalized[trade_idx], color='red', marker='o', zorder=5)

    label = f"({filing_dt.date()}) {ticker}"
    plt.plot(rel_days, normalized, label=label, alpha=0.3)


def plot_custom_ticker(ticker, data, filing_dt, plt):
    """Plot a custom reference ticker (like SPY)."""
    if ticker not in data.columns:
        print(f"No data for ticker: {ticker}")
        return

    series = data[ticker]
    price_window = series.loc[
        (series.index >= filing_dt - timedelta(days=DAYS_PAST)) &
        (series.index <= filing_dt + timedelta(days=DAYS_POST))
    ]

    dates = price_window.index.to_numpy()
    prices = price_window.to_numpy()

    delta_days = np.abs((dates - np.datetime64(filing_dt)).astype('timedelta64[D]'))
    norm_idx = delta_days.argmin()
    norm_base = prices[norm_idx]

    if norm_base == 0 or np.isnan(norm_base):
        print(f"Skipping {ticker} due to invalid norm_base")
        return

    normalized = prices / norm_base
    rel_days = (dates - np.datetime64(filing_dt)).astype('timedelta64[D]').astype(int)

    label = f"({filing_dt.date()}) {ticker}"
    plt.plot(rel_days, normalized, label=label)


def plot_avg_line(arrays, plt):
    """Plot the average normalized line from a list of normalized arrays."""
    max_len = max(len(arr) for arr in arrays)
    result = []

    for i in range(max_len):
        values = [arr[i] for arr in arrays if len(arr) > i and not np.isnan(arr[i])]
        result.append(np.mean(values) if values else np.nan)

    rel_days = list(range(-DAYS_PAST, len(result) - DAYS_PAST))
    plt.plot(rel_days, result, label="average performance", color="black")


def plot_entries(entries):
    """Plot all stock entries and custom tickers."""
    tickers = list(set(entry["Ticker"] for entry in entries))
    filing_dates = {
        entry["Ticker"]: datetime.strptime(entry["Filing Date"], "%Y-%m-%d %H:%M:%S")
        for entry in entries
    }

    min_filing = min(filing_dates.values())
    start_date = min_filing - timedelta(days=DAYS_PAST)
    end_date = max(filing_dates.values()) + timedelta(days=DAYS_POST)

    # Plot main tickers
    plt.figure(figsize=(14, 7))
    all_normalized = []

    data = interpolate_data(get_data(tickers, start_date, end_date))
    for entry in entries:
        plot_entry(entry, data, plt, all_normalized)

    plot_avg_line(all_normalized, plt)

    # Plot custom tickers
    custom_data = interpolate_data(get_data(CUSTOM_TICKER, start_date, end_date))
    for ticker in CUSTOM_TICKER:
        plot_custom_ticker(ticker, custom_data, min_filing, plt)

    # Finalize plot
    plt.title("Normalized Price Around Filing Dates\n(Red Dot = Trade Date, Black = Average)")
    plt.xlabel("Days Relative to Filing Date")
    plt.ylabel("Normalized Price (Filing Day = 1.0)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


# --- Entry Point ---
if __name__ == "__main__":
    entries = get_entries(SKIP_DUPLICATES)
    plot_entries(entries)
