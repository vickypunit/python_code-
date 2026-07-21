# WAP to demonstrate the use of DataFrame.
import pandas as pd
Data=pd.DataFrame({"RNO":[11,12,13,14,15,16],"NAME":["Punit","Shalini","Shivam","Akash","Ishita","Saurabh"],
"COURSE":["MCA","MCA","MCA","MCA","MCA","MCA"],"FEES":["55000","55000","55000","55000","55000","55000"],
"ADDRESS":["Bihar","Mirzapur","Bihar","Varanasi","Varanasi","Bihar"]})
print(Data)
print("Printing data of first 5 Rows:")
print(Data.head())
print("Printing data of last 5 Rows:")
print(Data.tail())
print("Number of items in DataFrame:")
print(len(Data))
print("Names of students: ")
print(Data['NAME'])
print(" Name and Fees of students: ")
print(Data[['NAME','FEES']])
print("Records having RNO morethan from 12: ")
print(Data[Data['RNO']>12])
