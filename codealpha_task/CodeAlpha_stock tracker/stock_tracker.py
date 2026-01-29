# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 135
}

total_investment = 0
portfolio = {}

print("📈 Welcome to Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("❌ Stock not available. Choose from given list.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    cost = stock_prices[stock] * quantity
    portfolio[stock] = portfolio.get(stock, 0) + cost
    total_investment += cost

    print(f"✅ Added {stock} worth ₹{cost}")

# Final Output
print("\n📊 Your Portfolio Summary:")
for stock, value in portfolio.items():
    print(f"{stock}: ₹{value}")

print(f"\n💰 Total Investment: ₹{total_investment}")

# Optional: Save result to file
save = input("\nDo you want to save this to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        for stock, value in portfolio.items():
            file.write(f"{stock}: ₹{value}\n")
        file.write(f"\nTotal Investment: ₹{total_investment}")
    print("📁 Saved successfully to portfolio.txt")
