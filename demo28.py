""" WAP to create a list with some duplicate items.
Now create a new list of items that are not duplicate .print new list.
find minimum and maximum number is newly created list """
list1 = [1, 2, 2, 3, 4, 4 , 5, 6, 6, 7]
list2 = []
for item in list1:
    if list1.count(item) == 1:
        list2.append(item)
print(list2)
print("minimum number in list2 is ", min(list2))
print("maximum number in list2 is ", max(list2)) 