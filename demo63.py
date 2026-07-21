""" WAP to search record of a friend from myfriends.csv file based on friend id.Read id of
a friend from the user to search the record"""
import csv 
search_id= input("Enter the id of friend to search:")
with open ('myfriends.csv', 'r') as my_file:
    csv_dict_reader = csv.DictReader(my_file)
    for row in csv_dict_reader:
        if row["FID"]==search_id:
                print("Record found in csv file")
                print("Friend id: ",row["FID"])
                print("Friend Name: ",row["NAME"])
                print("Friend Gender: ",row["GENDER"])
                print("Friend City: ",row["CITY"])
                isFound=True
if isFound==False:
    print("Record not found in csv file")
