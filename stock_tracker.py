# stock_tracker.py
"""
Simple Stock Portfolio Tracker (Task 2)
- Hardcoded stock prices (edit as you like)
- Enter stock symbols and quantities
- Shows per-stock value and total investment
- Optionally saves results to a CSV file
"""

import csv
from datetime import datetime

# Hardcoded prices (simplified scope as per task)
PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 120.0,
    "MSFT": 300.0,
    "AMZN": 95.0,
    "NFLX": 360.0,
    "FB": 220.0
}

def get_positive_int(prompt):
    while True:
        val = input(prompt).strip()
        if val == "":
            return None
        if val.isdigit() and int(val) >= 0:
            return int(val)
        print("Please enter a non-negative integer (or press Enter to stop).")

def main():
    print("=== Simple Stock Portfolio Tracker ===")
    print("Known tickers:", ", ".join(sorted(PRICES.keys())))
    print("Type the ticker symbol (e.g. AAPL) then quantity. Press Enter on ticker to finish.\n")

    portfolio = []
    while True:
        ticker = input("Ticker (or Enter to finish): ").strip().upper()
        if ticker == "":
            break

        if ticker not in PRICES:
            print(f"Warning: '{ticker}' not in price list. You can still enter it but price will be 0.")
            use_unknown = input("Do you want to add it anyway? (y/N): ").strip().lower()
            if use_unknown != "y":
                continue
            price = 0.0
        else:
            price = PRICES[ticker]

        qty = get_positive_int(f"Quantity of {ticker}: ")
        if qty is None:
            print("No quantity entered — skipping this ticker.")
            continue

        value = round(price * qty, 2)
        portfolio.append({"ticker": ticker, "price": price, "qty": qty, "value": value})
        print(f"Added: {ticker} x {qty} @ {price} = {value}\n")

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    total = round(sum(item["value"] for item in portfolio), 2)

    print("\n=== Portfolio Summary ===")
    print(f"{'Ticker':<8}{'Price':>10}{'Qty':>8}{'Value':>12}")
    for item in portfolio:
        print(f"{item['ticker']:<8}{item['price']:>10.2f}{item['qty']:>8}{item['value']:>12.2f}")
    print("-" * 38)
    print(f"{'TOTAL':<8}{'':>10}{'':>8}{total:>12.2f}")

    # Save option
    save = input("\nSave summary to CSV file? (Y/n): ").strip().lower()
    if save == "" or save == "y":
        filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Ticker", "Price", "Qty", "Value"])
            for item in portfolio:
                writer.writerow([item["ticker"], item["price"], item["qty"], item["value"]])
            writer.writerow([])
            writer.writerow(["TOTAL", "", "", total])
        print(f"Saved: {filename}")

if __name__ == "__main__":
    main()
