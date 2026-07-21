"""WAP to create a dataframe having name and dob of 6 persons.Convert 
dob column in date time and after that print all record in ascending order
of dob """
import pandas as pd
dob_dict = {
    "pname": ["Punit", "Shalini", "Sahil", "Shubham Priya", "Ekansh", "Saurabh Pathak"],
    "dob": ["02-03-2001", "30-01-2003", "13-01-2002", "04-09-2000", "04-03-2020", "25-07-1991"]
}
date_df = pd.DataFrame(dob_dict)
date_df["dob"] = pd.to_datetime(date_df["dob"], format='%d-%m-%Y')
sorted_df = date_df.sort_values(by="dob")
print("All records sorted by DOB:")
print(sorted_df)

