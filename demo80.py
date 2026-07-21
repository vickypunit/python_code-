import pandas as pd
stu_df = pd.DataFrame({
    "RNO": [30, 40, 41, 3, 15, 38, 51],
    "NAME": ["Punit", "Shalini", "Shivam", "Akash", "Ishita", "Saurabh", "Shubham Priya"],
    "COURSE": ["MCA""MCA","MCA","MCA","MCA","MCA","MCA"],
    "FEES": ["52500", "55000", "52250", "55000", "55000", "50000", "55000"],
    "ADDRESS": ["Patna", "Mirzapur", "Ara", "Balia", "Varanasi", "Ara", "Jahanabaad"],
    "AGE": [24, 20, 23, 25, 24, 25, 24]
}) 
print("Original DataFrame:")
print(stu_df)
print(stu_df.iloc[0])
print(stu_df.loc[1])
sorted_by_RNO = stu_df.sort_values("RNO")
print(sorted_by_RNO)
group_by_ADDRESS = stu_df.groupby("ADDRESS")
print(group_by_ADDRESS.size())
group_by_FEES = stu_df.groupby("FEES")
print(group_by_FEES.size())
stu_df["AGE"] =stu_df["AGE"]+2 
print(stu_df) 