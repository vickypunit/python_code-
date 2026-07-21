""" WAP to demonstrate the use of working with date and time using pandas."""
import pandas as pd
prod_dict={"pid":[101,105,102,108,106],
           "pname":["mouse","laptop","keyboard","pendrive","ssd"],
           "mfg_dt":["01-05-2010","15-08-2015","05-11-2017","31-08-2005","25-06-2024"],
           "price":[467,32500,4000,3500,800]}
prod_df=pd.DataFrame(prod_dict)
prod_df["mfg_dt"]=pd.to_datetime(prod_df["mfg_dt"],format='%d-%m-%Y')
print("After converting a column into  datetime: ",prod_df)
print("Date: ",prod_df["mfg_dt"].dt.day)
print("Month: ",prod_df["mfg_dt"].dt.month)
print("Year: ",prod_df["mfg_dt"].dt.year)
print("Day_of_week: ",prod_df["mfg_dt"].dt.day_name())
x=prod_df[prod_df["mfg_dt"]>'31-12-2014']
print("Filtered data: ")
print(x)
y=prod_df[prod_df["mfg_dt"]<'31-12-2014']
print("Refiltered data: ")
print(y)
new_df=prod_df[(prod_df["mfg_dt"]>='01-01-2011')&
               (prod_df["mfg_dt"]<='31-12-2020')]
print("Poduct manufactured b/w 2011 to 2020: ")
print(new_df)



