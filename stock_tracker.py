# Stock prices (fixed values)
prices = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "MSFT": 330, "AMZN": 130}

total = 0
report = ""

print("Available stocks:", ", ".join(prices))

while True:
    name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if name == "DONE":
        break

    if name not in prices:
        print("Stock not found. Try again.")
        continue

    quantity = input("Enter quantity: ")
    if not quantity.isdecimal():
        print("Please enter a whole number.")
        continue

    value = prices[name] * int(quantity)
    total += value

    line = f"{name}: {quantity} x {prices[name]} = {value}"
    print(line)
    report += line + "\n"

print("\nTotal investment value:", total)

# Save the result in a text file
with open("portfolio.txt", "w") as file:
    file.write(report)
    file.write(f"Total investment value: {total}\n")

print("Result saved in portfolio.txt")
