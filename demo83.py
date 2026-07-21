# WAP to read myfriends.csv file and save data of male
#  and female friends in separate-separate csv file.
import pandas as pd
friends_df = pd.read_csv("myfriends.csv")
male_friends = friends_df[friends_df['GENDER'].str.lower() == 'M']
male_friends.to_csv("male_friends.csv", index=False)
female_friends = friends_df[friends_df['GENDER'].str.lower() == 'F']
female_friends.to_csv("female_friends.csv", index=False)