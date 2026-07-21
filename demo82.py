# WAP to read data from csv file and perform some modifications on that data .save modified
# data in a csv file by using pandas library reading and writing data from csv.
import pandas as pd
friends_df=pd.read_csv("myfriends.csv")
sorted_data=friends_df.sort_values(by="FID")
print(sorted_data)
sorted_data.to_csv("updated_friends.csv",index=False)
print("Updated")
