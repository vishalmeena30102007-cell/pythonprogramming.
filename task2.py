# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 150
}

total_investment = 0

print("📈 Welcome to Stock Portfolio Tracker\n")

# Number of stocks user wants to enter
num_stocks = int(input("How many stocks do you want to add? "))

# Loop for stock input
for i in range(num_stocks):

    stock_name = input("\nEnter stock name (AAPL, TSLA, GOOG, MSFT, AMZN): ").upper()

    quantity = int(input("Enter quantity: "))

    # Check if stock exists
    if stock_name in stock_prices:

        stock_value = stock_prices[stock_name] * quantity

        total_investment += stock_value

        print(f"✅ {stock_name} added.")
        print(f"Value = ${stock_value}")

    else:
        print("❌ Stock not found!")

# Final Result
print("\n📊 Total Investment Value = $", total_investment)

# Optional: Save result to file
save = input("\nDo you want to save result to file? (yes/no): ").lower()

if save == "yes":

    file = open("portfolio.txt", "w")

    file.write(f"Total Investment Value = ${total_investment}")

    file.close()

    print("✅ Result saved in portfolio.txt file")

else:
    print("❌ File not saved")