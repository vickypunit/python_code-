#WAP to read data of myfriends csv files and replace record of 3rd friend,then upadate file
import csv
with open("myfriends.csv", "r") as my_file:
    csv_reader = list(csv.reader(my_file)) 
csv_reader[2] = [2,"Amit", "M", "Delhi"]  
with open("myfriends.csv", "w", newline='') as my_file:
    csv_writer = csv.writer(my_file)
    csv_writer.writerows(csv_reader)

print("Record updated successfully.")