# WAP to red and print of an excel file by using pandas.
import pandas as pd
city_df = pd.read_excel("city_data1.xlsx")
city_df["cityname"] = city_df["cityname"].str.capitalize()
city_df["state"] = city_df["state"].str.upper()
city_df["state"] = city_df["state"].replace({
    "UP": "Uttar Pradesh",
    "MP": "Madhya Pradesh"
})
city_df["state"] = city_df["state"].str.title()
print(city_df["cityname"])
print(city_df["state"])
city_df["cmname"] = ["Yogi Adityanath" if state == "Uttar Pradesh" else 
                     "Shivraj Singh Chouhan" if state == "Madhya Pradesh" else 
                     "Nitish Kumar" for state in city_df["state"]]
city_df.to_excel("updated_city_data.xlsx", index=False)
print(city_df["cmname"])