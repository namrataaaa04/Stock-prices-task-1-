import csv
from datetime import datetime

STOCK_PRICES = {
    "AAPL": 180, "TSLA": 250, "GOOGL": 140,
    "AMZN": 175, "MSFT": 410, "NFLX": 600, "META": 480
}


def show_stocks():
    print("\n" + "=" * 30)
    print(f"{'Ticker':<8}{'Price':>10}")
    print("-" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<8}${price:>9}")
    print("=" * 30)


def get_portfolio():
    show_stocks()
    print("Enter stocks (or 'done')")
    portfolio = {}
    while True:
        symbol = input("Symbol: ").upper().strip()
        if symbol in ("", "DONE"):
            break
        if symbol not in STOCK_PRICES:
            print("Unknown symbol. Try again.")
            continue
        try:
            quantity = int(input("Qty: "))
            if quantity <= 0:
                print("Qty must be > 0")
                continue
        except ValueError:
            print("Invalid quantity")
            continue
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
    return portfolio


def calc_total(portfolio):
    total_value = 0
    summary_rows = []
    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total_value += value
        summary_rows.append((symbol, quantity, price, value))
    return total_value, summary_rows


def save_csv(summary_rows, total_value):
    if input("Save to CSV? (y/n): ").lower().strip() != 'y':
        return
    filename = 'portfolio_summary.csv'
    with open(filename, 'w', newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Stock", "Qty", "Price", "Value"])
        for row in summary_rows:
            writer.writerow(row)
        writer.writerow([])
        writer.writerow(["Total", "", "", total_value])
        writer.writerow(["Generated on", datetime.now().strftime("%Y-%m-%d %H:%M")])
    print(f"Saved to {filename}")


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered. Bye.")
        return
    total_value, summary_rows = calc_total(portfolio)
    print("\n" + "-" * 40)
    print(f"{'Stock':<8}{'Qty':<6}{'Price':<8}{'Value':>8}")
    print("-" * 40)
    for symbol, quantity, price, value in summary_rows:
        print(f"{symbol:<8}{quantity:<6}{price:<8}{value:>8}")
    print("-" * 40)
    print(f"{'TOTAL':<22}{total_value:>8}")
    save_csv(summary_rows, total_value)


if __name__ == '__main__':
    main()
