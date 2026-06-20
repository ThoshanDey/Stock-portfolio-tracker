# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 135
}

portfolio = {}
total_investment = 0

print("===== Stock Portfolio Tracker =====")
print("Available Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Number of different stocks user wants to add
num_stocks = int(input("\nHow many different stocks do you own? "))

# Taking user input
for i in range(num_stocks):
    while True:
        stock_name = input(f"\nEnter stock symbol #{i + 1}: ").upper()

        if stock_name in stock_prices:
            break
        else:
            print("Invalid stock symbol! Please choose from the available stocks.")

    quantity = int(input(f"Enter quantity of {stock_name}: "))

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

# Display portfolio summary
print("\n===== Portfolio Summary =====")

output_lines = []
output_lines.append("===== Portfolio Summary =====\n")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(
        f"{stock}: {quantity} shares × ${price} = ${investment}"
    )

    output_lines.append(
        f"{stock}: {quantity} shares × ${price} = ${investment}\n"
    )

print(f"\nTotal Investment Value: ${total_investment}")

output_lines.append(
    f"\nTotal Investment Value: ${total_investment}\n"
)

# Save results to a text file
save = input("\nDo you want to save the report to a text file? (yes/no): ").lower()

if save == "yes":
    filename = "portfolio_report.txt"

    with open(filename, "w") as file:
        file.writelines(output_lines)

    print(f"Report saved successfully as '{filename}'.")

print("\nThank you for using the Stock Portfolio Tracker!")