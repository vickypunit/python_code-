import csv
with open('myfriends.csv', 'r') as my_file:
    csv_dict_reader = csv.DictReader(my_file)
    friend_list = list(csv_dict_reader)
    sorted_data = sorted(friend_list, key=lambda r: int(r["FID"]))

with open('myfriends.csv', 'w', newline="") as my_file:
    attribute_list = ["FID", "NAME", "GENDER", "CITY"]
    csv_dict_writer = csv.DictWriter(my_file, fieldnames=attribute_list)
    csv_dict_writer.writeheader()
    csv_dict_writer.writerows(sorted_data)

print("Sorted records have been updated in the CSV file.")