import csv

#  hard code stock price
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "MSFT": 320,   # Microsoft
    "GOOGL": 140   # Google
}



portfolio = {}


print("Welcome to Stock Portfolio Tracker!")
print("Available Stock:", ", ".join(stock_prices.keys()))
print("Type 'done' when finished.\n")


while True:
    stock = input("Enter stock symbol: ").upper()

   
    if stock == "DONE":
     break


    if stock not in stock_prices:
        print("Stock not found! please choose from:", ", ".join(stock_prices.keys()))

        continue

    try:
        quantity= int(input(f"Enter quantity for {stock}: ")) 

    except ValueError:
        print("please enter valid number for quantity.")
        continue


    portfolio[stock] =  portfolio.get(stock, 0) + quantity

# calculate total invesment
total_investment= sum(stock_prices[s] * q for s, q in portfolio.items())


# Display result
print(f"Your total invesment value is ${total_investment}")

# save to csv

with open("portfolio.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Stock", "Quantity", "Price", "Total value"])

    for stock, qty in portfolio.items():
        price= stock_prices[stock]
        writer.writerow([stock, qty, price, price * qty])

    writer.writerow(["", "", "Grand Total", total_investment])   


print("\nPortfolio saved to 'portfolio.csv' successfully!")
