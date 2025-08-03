from datetime import datetime

FIELD_NAMES = [
    "Ticker",
    "Company Name",
    "Insider Name",
    "Title",
    "Trade Type",
    "Price",
    "Qty",
    "Owned",
    "Delta Own",
    "Value"
]

def is_timestamp(line: str) -> bool:
    """Check if a string is a timestamp of the form YYYY-MM-DD HH:MM:SS."""
    try:
        datetime.strptime(line.strip(), "%Y-%m-%d %H:%M:%S")
        return True
    except ValueError:
        return False

def is_date(line: str) -> bool:
    """Check if a string is a date of the form YYYY-MM-DD."""
    try:
        datetime.strptime(line.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False

def parse_data_block(lines, skip_duplicates: bool = True):
    """
    Parse lines of text into structured entries.

    Parameters:
        lines: list of strings from the text file
        skip_duplicates: if True, skip entries with duplicate tickers

    Returns:
        List of parsed entry dictionaries
    """
    entries = []
    seen_tickers = set()
    i = 0

    while i < len(lines) - 2:
        if is_timestamp(lines[i]) and is_date(lines[i + 1]):
            filing_date = lines[i].strip()
            trade_date = lines[i + 1].strip()
            data_line = lines[i + 2].strip()
            i += 3

            values = data_line.split('\t')[:len(FIELD_NAMES)]
            entry = dict(zip(FIELD_NAMES, values))
            entry["Filing Date"] = filing_date
            entry["Trade Date"] = trade_date

            ticker = entry.get("Ticker")
            if skip_duplicates and ticker in seen_tickers:
                continue

            entries.append(entry)
            seen_tickers.add(ticker)
        else:
            i += 1

    return entries

def get_entries(skip_duplicates: bool = True):
    """
    Load and parse insider trading entries from 'paste.txt'.

    Parameters:
        skip_duplicates: if True, skip entries with duplicate tickers

    Returns:
        List of parsed entry dictionaries
    """
    with open("paste.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
    return parse_data_block(lines, skip_duplicates)
