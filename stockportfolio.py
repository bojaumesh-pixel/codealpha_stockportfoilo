stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
}
print("Available stocks and their prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")
total_investment = 0
n = int(input("Enter number of stocks you want: "))
for i in range(n):
    stock_name = input("Enter available stock name: ").upper()
    quantity = int(input("Enter quantity: "))
    if stock_name in stock_prices:
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
        print(f"{stock_name} -> Price: {stock_prices[stock_name]}, "
              f"Quantity: {quantity}, Investment: {investment}")
    else:
        print("Stock not found!")
print("\nTotal Investment Value =", total_investment)
save = input("Do you want to save the result? (yes/no): ").lower()
if save == "yes":
    file = open("portfolio.txt", "w")
    file.write(f"Total Investment Value = {total_investment}")
    file.close()
    print("Result saved in portfolio.txt")
else: 
    print("Result not saved")