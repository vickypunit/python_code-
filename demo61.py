#write a program to search a name in csv file of friends.
#print message that can found or not .
import csv
search_name=input("enter a name to search: ")
isFound=False
with open("myfriends.csv","r")as my_file:
    csv_reader = csv.reader(my_file)
    for row in csv_reader:
        if search_name in row[1]:
            isFound=True
if isFound:
    print("Record found in csv file.")
else:
    print("Record not found in csv file.")