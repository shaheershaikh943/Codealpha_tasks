# Dictionary storing stock symbols and their current prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 175,
    "MSFT": 430,
    "AMZN": 195
}

# Variable to store the total investment value
total_value = 0

# Get stock symbols from the user (multiple symbols separated by commas)
user_stocks = str(input(
    "AAPL,TSLA,GOOGL,MSFT,AMZN\n"
    "Enter Stock Symbols (If there are multiple, separate them with commas): "
).upper())

# Get the corresponding quantities of each stock
stocks_quantity = str(input(
    "Enter Stock Quantities (Separate multiple quantities with commas respectively): "
))

# Convert the comma-separated input into lists
user_stocks = user_stocks.split(",")
stocks_quantity = stocks_quantity.split(",")

# Calculate the value of each stock and the total investment
for stocks, quantity in zip(user_stocks, stocks_quantity):

    # Display the price of one share of the current stock
    print(f"Price of 1 {stocks} Stock is {stock_prices[stocks]}")

    # Calculate the total value of the current stock holding
    value = int(quantity) * stock_prices[stocks]

    # Display the total value for the current stock
    print(f"Price of {quantity} {stocks} Stock is {value}")

    # Add the current stock value to the total investment
    total_value += value

# Display the final investment value
print(f"Total Investment is {total_value}")