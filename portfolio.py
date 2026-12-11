import csv
import os
from datetime import datetime

import yfinance as yf

# ---------------- CONFIGURATION ----------------

DATASET_FILE = "constituents.txt"
OUTPUT_FILE = "portfolio_summary.csv"

portfolio = []


# ---------------- LOAD STOCK INFORMATION ----------------

def load_stock_data():
    companies = {}

    if os.path.exists(DATASET_FILE):
        try:
            with open(DATASET_FILE, "r", newline="", encoding="utf-8-sig") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    symbol = row["Symbol"].strip().upper()
                    companies[symbol] = row["Security"].strip()

        except (OSError, KeyError, csv.Error) as error:
            print("Dataset warning:", error)

    return companies


companies = load_stock_data()


# ---------------- INPUT VALIDATION ----------------

def get_positive_float(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Enter a value greater than zero.")
                continue

            return value

        except ValueError:
            print("Invalid input. Enter a numeric value.")


def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Quantity must be greater than zero.")
                continue

            return value

        except ValueError:
            print("Enter a valid whole number.")


# ---------------- FETCH LIVE STOCK PRICE ----------------

def get_current_price(symbol):
    try:
        ticker = symbol.replace(".", "-")
        stock = yf.Ticker(ticker)

        price = stock.fast_info["last_price"]

        if price is None or price <= 0:
            raise ValueError("Price unavailable")

        return float(price)

    except Exception:
        try:
            history = stock.history(period="5d")

            if not history.empty:
                return float(history["Close"].dropna().iloc[-1])

        except Exception:
            pass

    print("Unable to fetch price for", symbol)
    return None


# ---------------- ADD STOCK TO PORTFOLIO ----------------

def add_stock():
    symbol = input("\nEnter stock ticker: ").strip().upper()

    if not symbol or not all(c.isalnum() or c in ".-" for c in symbol):
        print("Invalid ticker symbol.")
        return

    buy_price = get_positive_float("Enter purchase price: ")
    quantity = get_positive_integer("Enter number of shares: ")

    company = companies.get(symbol, symbol)

    stock = {
        "symbol": symbol,
        "company": company,
        "buy_price": buy_price,
        "quantity": quantity,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    portfolio.append(stock)

    print("\nStock successfully added!")
    print("Company:", company)
    print("Symbol:", symbol)
    print("Investment:", round(buy_price * quantity, 2))


# ---------------- CALCULATE PORTFOLIO ----------------

def calculate_portfolio():
    total_investment = 0
    total_value = 0
    results = []

    print("\nFetching current stock prices...\n")

    for stock in portfolio:

        symbol = stock["symbol"]
        buy_price = stock["buy_price"]
        quantity = stock["quantity"]

        current_price = get_current_price(symbol)

        if current_price is None:
            continue

        invested = buy_price * quantity
        current_value = current_price * quantity

        gain_loss = current_value - invested

        percentage = (gain_loss / invested) * 100

        results.append({
            **stock,
            "current_price": current_price,
            "invested": invested,
            "current_value": current_value,
            "gain_loss": gain_loss,
            "percentage": percentage
        })

        total_investment += invested
        total_value += current_value

    return results, total_investment, total_value


# ---------------- DISPLAY PORTFOLIO ----------------

def view_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    results, investment, value = calculate_portfolio()

    if not results:
        print("Unable to calculate portfolio.")
        return

    print("\n" + "=" * 95)
    print("                 STOCK PORTFOLIO PERFORMANCE")
    print("=" * 95)

    print(
        f"{'SYMBOL':<10}{'BUY PRICE':>12}"
        f"{'SHARES':>10}{'CURRENT':>12}"
        f"{'VALUE':>15}{'GAIN/LOSS':>15}"
    )

    print("-" * 95)

    for item in results:
        print(
            f"{item['symbol']:<10}"
            f"{item['buy_price']:>12.2f}"
            f"{item['quantity']:>10}"
            f"{item['current_price']:>12.2f}"
            f"{item['current_value']:>15.2f}"
            f"{item['gain_loss']:>15.2f}"
        )

    total_gain = value - investment
    total_percentage = (total_gain / investment) * 100

    print("-" * 95)
    print(f"Total Investment : {investment:.2f}")
    print(f"Current Value    : {value:.2f}")
    print(f"Total Gain/Loss  : {total_gain:.2f}")
    print(f"Portfolio Return : {total_percentage:.2f}%")
    print("=" * 95)


# ---------------- EXPORT CSV REPORT ----------------

def export_csv():
    if not portfolio:
        print("\nNo portfolio data to export.")
        return

    results, investment, value = calculate_portfolio()

    if not results:
        print("No valid prices available. CSV was not updated.")
        return

    fields = [
        "date", "symbol", "company", "buy_price",
        "quantity", "current_price", "invested",
        "current_value", "gain_loss", "percentage"
    ]

    try:
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)

            writer.writeheader()

            for item in results:
                writer.writerow({
                    field: item[field] for field in fields
                })

        print("\nCSV report generated successfully!")
        print("File:", OUTPUT_FILE)

    except OSError as error:
        print("Error saving CSV:", error)


# ---------------- MAIN MENU ----------------

def main():
    while True:

        print("\n" + "=" * 45)
        print("       STOCK PORTFOLIO TRACKER")
        print("=" * 45)

        print("1. Add Stock")
        print("2. View Portfolio Performance")
        print("3. Export Portfolio to CSV")
        print("4. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_stock()

        elif choice == "2":
            view_portfolio()

        elif choice == "3":
            export_csv()

        elif choice == "4":
            if portfolio:
                export_csv()

            print("\nThank you for using Stock Portfolio Tracker!")
            break

        else:
            print("\nInvalid choice. Please select 1 to 4.")


# ---------------- PROGRAM ENTRY POINT ----------------

if __name__ == "__main__":
    main()