import csv

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 175,
    "AMZN": 190
}

print("Available stocks:")
for symbol, price in stocks.items():
    print(f"{symbol}: ${price}")

symbol = input("Enter stock symbol: ").upper()
quantity = int(input("Enter quantity: "))

if symbol in stocks:
    price = stocks[symbol]
    total = price * quantity

    print("Portfolio Summary")
    print(f"Stock: {symbol}")
    print(f"Price per share: ${price}")
    print(f"Quantity: {quantity}")
    print(f"Total investment: ${total}")

    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Price per Share", "Quantity", "Total Investment"])
        writer.writerow([symbol, price, quantity, total])

    print("Data saved to portfolio.csv")
else:
    print("Stock not found")