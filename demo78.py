# WAP tocreate a series with 10 items.
# Now update(increase) all items by 5 and print newly created list.
import pandas as pd
my_series=pd.Series([45,23,16,29,30,42,51,10,12,56])
print(my_series)
updated_series = my_series + 5
print("Updated Series : ",updated_series)
