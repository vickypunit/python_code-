""" WAP to save data of any 4 frinds in a friend.csv file from a list of python """
import csv
with open("friend.csv","w",newline='') as my_file:
    csv_writer=csv.writer(my_file)
    csv_writer.writerow(["FID","NAME","AGE","MOBNO"])
    csv_writer.writerow(["1","Vipin Kumar","25","98786798676"])
    csv_writer.writerow(["2","Rahul Raj","22","9875646565"])
    csv_writer.writerow(["3","Kusum Kumari","24","9876647566"])
print("Record of 3 friends saved in csv file.")     