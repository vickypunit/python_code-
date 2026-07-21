""" WAP to demonstrate the use of series in pandas."""
import pandas as pd
my_series=pd.Series([45,23,16,29,30,42,51,10])
print(my_series)
print("Sum of all items: ",my_series.sum())
print("Header Rows(First 5 records): ",my_series.head())
print("Last 5 Items: ",my_series.tail())
print("Descriptions of series: ",my_series.describe())
print("Detatype of series: ",my_series.dtypes)
print("Item of index 2: ",my_series[2])
even_items=my_series[my_series % 2==0]
print("Even items: ",even_items)
s=sorted(my_series)
print("Sorted items are: ",s)

