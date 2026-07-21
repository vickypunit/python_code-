""" task 5.4  """
cleared_data=[];
with open("kss_2025.txt","r") as my_file:
    data_list = my_file.readlines()
    for data in data_list:
        if data.strip()!="":
            cleared_data.append(data)
with open("kss_2025.txt","w",newline="") as my_file: 
    my_file.writelines(cleared_data)