""" WAP to search an item in tuple.also print first occurance of index if item found 
also print number of occurance of search item ."""

"""nums = (45, 78, 32, 85, 12, 47, 80, 35, 32, 40)
item = int(input("Enter the item to search: "))
if item in nums:
    first_index = nums.index(item)
    count = nums.count(item)
    print(f"{item} found at index {first_index}")
    print(f"{item} occurs {count} time(s) in the tuple")
else:
    print(f"{item} not found in the tuple")"""

my_tuple= (45, 78, 32, 85, 12, 47, 80, 35, 32, 40)
search_value=int(input("Enter a number: "))
isFound=search_value in my_tuple
if isFound==True:
     findex=my_tuple.index(search_value)
     print("item found at index: ",findex)
     count=my_tuple.count(search_value)
     print("no of occurance of search value in tuple:  ",count)
else:
     print("item not found")     
