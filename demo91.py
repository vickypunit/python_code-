"""WAP to create a dataframe having name and dob of 6 person 
perform resempling of data in that dataframe"""
import pandas as pd
person_dict = {
    "pname": ["Punit", "Shalini", "Sahil", "Shubham Priya", "Ekansh", "Saurabh Pathak"],
    "dob": ["02-03-2001", "30-01-2003", "13-01-2002", "04-09-2000", "04-03-2020", "25-07-1991"]
}
person_df=pd.DataFrame(person_dict)
person_df["dob"]=pd.to_datetime(person_df["dob"],format='%d-%m-%Y')
person_df.set_index("dob",inplace=True)
yearly_data=person_df.resample("YE").count()
print(yearly_data)
monthly_data=person_df.resample("ME").count()
print(monthly_data)