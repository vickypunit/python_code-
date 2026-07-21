""" WAP to read data of a csv file and print that data."""
import csv
with open ("friend.csv","r",newline="")as my_file:
    csv_reader=csv.reader(my_file)
    for row in csv_reader:
        print(row[0]+"  "+row[1]+"  "+row[2]+"  "+row)