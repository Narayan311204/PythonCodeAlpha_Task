
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOD": 300,
    "AMZN": 360,
    "ACNT": 450,
    "TANT": 550
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found try again.")
        continue

    quantity = int(input(f"Enter quantity for {stock}: "))

    investment = stock_prices[stock] * quantity
    total_investment += investment

    print(f"Added {quantity} shares of {stock}. Value = ${investment}")


print("\n--------------------------------")
print("Total Investment Value: $", total_investment)
print("--------------------------------")


save = input("Do you want to save the result to a text file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_result.txt", "w") as file:
        file.write(f"Total Investment Value: ${total_investment}")

    print("Result saved to 'portfolio_result.txt'")
