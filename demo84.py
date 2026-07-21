# WAP to red and print of an excel file by using pandas.
import pandas as pd
city_df=pd.read_excel("city_data.xlsx")
#print(city_df)
#manipulation
city_df["cityname"]=city_df["cityname"].str.capitalize()
print(city_df["cityname"])
city_df[city_df["state"].str.upper()=="UP"]="Uttar Pradesh"
city_df[city_df["state"].str.upper()=="MP"]="Madhya Pradesh"
city_df["state"]=city_df["state"].str.title()
print(city_df["state"])