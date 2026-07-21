""" WAP to print of items in a list .Also search an item in list """
nums=[45,78,32,85,12,47,80,35,32,40]
count=len(nums)
print("Number of items in a list:  ",count)
search_value=int(input("Enter a number to search for : "));
result=nums.count(search_value)
print("search_value: ",result)
if result>0:
    print("Item found")
else:
    print("Item not found")    