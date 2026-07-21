""" WAP to save data of any 4 friends in a friend.csv from a list of python.
Read records of friends from the user. Attributes of friends are - fid,name,gender and city."""
import csv 
friends_list=[["FID","NAME","GENDER","CITY"]]
for x in range(5):
    print("Enter a record of friend  ",(x+1)," :")
    fid=int(input("Enter ID of friend:  "))
    name=input("Enter Name of friend:  ")
    gender=input("Enter gender of friend:  ")
    city=input("Enter city of friend:  ")
    friends_list.append([fid,name,gender,city])
print("Record of Friends:  ",friends_list)    

#step2: opening a csv file to write data from list
with open ("myfriends.csv","w",newline="")as my_file:
    csv_writer=csv.writer(my_file)
    csv_writer.writerows(friends_list)
print("Records of 5 friends saved in csv file.")