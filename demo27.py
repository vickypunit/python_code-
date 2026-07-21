""" WAP to create a tuple and create a list.check the items of list in tuple .if item is not in tuple 
then add item inside another list, print the newly created list"""

my_list=[45, 78, 32, 85, 12, 47, 80, 35, 32, 40]
my_tuple= (33,44,46,77,2,34,56,57,89)
# check the items of list in tuple .if item is not in tuple
new_list=[]
for item in my_list:
    if item not in my_tuple:
        new_list.append(item)
print(new_list)