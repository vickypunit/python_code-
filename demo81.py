""" WAP to read and print data of a csv file by using pandas library """
import pandas as pd
friends_df=pd.read_csv("myfriends.csv")
print(friends_df)