# WAP to save data pf any 4 friends in friend.csv file from a list of Python.
import csv
with open("friend.csv","w",newline="")as my_file:
    csv_writer=csv.writer(my_file)
    friend_list=(["FID","NAME","AGE","MOBNO"],
                [1,"Shivam Kumar",22,"9523895847"],
                [2,"Sahil Kumar",65,"6265845126"],
                [3,"Arya Singh",18,"6325146295"],
                [4,"Rohit Sharma",40,"541849523"])
    csv_writer.writerows(friend_list)
print("Records of 3 friends saved in csv file.")