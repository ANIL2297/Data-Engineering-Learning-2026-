import csv
with open ("stock_prices.csv") as f:
    data = list(csv.reader(f))
    print(data)