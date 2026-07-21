import csv
with open("data.csv","w",newline="")as my_file:
    csv_writer=csv.writer(my_file)
    csv_writer.writerow(["John",25])
    csv_writer.writerow(["Alice",30])
    csv_writer.writerow(["Bob",22])