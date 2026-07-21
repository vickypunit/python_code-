import csv

# Step 1 :- Reading data in a list
friend_list=[["FID","NAME","GENDER","CITY"]]
for x in range(1,2):
    print("Enter record of Friend :",x)
    fid=int(input("Enter Friend ID :"))
    name=input("Enter Friend Name :")
    gender=input("Enter Friend Gender :")
    city=input("Enter Friend City :")
    friend_list.append([fid,name,gender,city])
# print("Records of Friends :",friend_list)
# Step 2 :- Opening a csv file to write data of list
with open("details.csv","w",newline="") as my_file:
    csv_writer=csv.writer(my_file)
    csv_writer.writerows(friend_list)
print("Data Saved Sucessfully.")