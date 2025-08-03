# Open Insider Backtest

A simple Python script to visualize and analyze the performance of insider trades using data from [openinsider.com](http://www.openinsider.com/) and historical stock prices from Yahoo Finance.

---

## 🚀 Features

- Visualize stock price development before and after filing dates
- Highlight trade and filing dates with contextual shading
- Normalize and compare multiple insider trades over time
- Overlay S&P 500 (or custom tickers) as benchmarks
- Automatically skip duplicate entries if configured

---

## 🧩 How It Works

1. Copy insider trade data from [OpenInsider](https://www.openinsider.com/) and paste it into a file named `paste.txt`
2. The script parses and cleans the data
3. Stock price data is downloaded using `yfinance`
4. A matplotlib plot shows:
   - The trade date (red line/dot)
   - The filing date (blue line)
   - Price movement relative to the filing date
   - Optional average performance line across all trades
   - Optional reference ticker (e.g., SPY)

---

## 📄 Example

If you want to see the performance of filings with medium-sized purchases from 500 days ago:

- Tick the box **P - Purchase**
- Set **Traded K$** to `200 - 500`
- Add a delay using **N Days Ago** (`500`)

📋 Paste the results from OpenInsider into `paste.txt`:

```
2024-03-20 19:10:32
2024-03-18
RMAX	Re/max Holdings, Inc.	Peterson Adam K	10%	P - Purchase	$7.64	+54,000	3,037,843	+2%	+$412,560				
2024-03-19 17:21:53
2024-03-15
AX	Axos Financial, Inc.	Wardell-Smith Sara	Dir	P - Purchase	$49.75	+5,000	5,000	New	+$248,750				
2024-03-19 16:28:56
2024-03-15
AAP	Advance Auto Parts Inc	Windom Brent	Dir	P - Purchase	$80.57	+2,683	2,683	New	+$216,173			
...
```

Then run:

```bash
python plot_all.py
```

To visualize it. It should look something like this:

![Example](screenshots/Figure_1.png)

---

## ⚙️ Configuration

Inside the `.py` files, you can modify parameters like:

```python
SKIP_DUPLICATES = True        # Skip duplicate tickers in input
DAYS_PAST = 50                # Days before filing/trade to display
DAYS_POST = 365               # Days after filing/trade to display
CUSTOM_TICKER = ["SPY"]       # Optional benchmark ticker(s)
```

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/open-insider-backtest.git
cd open-insider-backtest
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create `paste.txt` with insider trade data

4. Run one of the scripts:

```bash
python plot_all.py
# or
python plot_seperate.py
```

---

## ✅ Dependencies

The following packages are required:

- `yfinance`
- `matplotlib`
- `pandas`
- `numpy`

You can install them manually via:

```bash
pip install yfinance matplotlib pandas numpy
```

Or use the `requirements.txt`.

---

## ⚠️ Disclaimer

This tool is intended for **educational and personal use only**.

- Always ensure you comply with the [OpenInsider](https://www.openinsider.com/) terms of service and any local data regulations.
- This project does **not provide financial advice**, and the results or visualizations should **not** be used to make investment decisions.
- All data used is public and must be manually copied by the user. This tool does **not perform web scraping**.

Use at your own risk.

---

## 📜 License

MIT License – free for personal and commercial use.

---

## 🙌 Credits

- Insider data from [OpenInsider](http://openinsider.com/)
- Price data via [Yahoo Finance](https://finance.yahoo.com/) using `yfinance`
