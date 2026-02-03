import pandas as pd
Data = pd.read_csv('stock_prices.csv')
print(Data)
print(Data.columns)
print(list(Data.index))
Data2= pd.read_csv('stock_prices.csv',usecols=["310"])
print(Data2)
print(Data2.head(2))
print(Data.dtypes)