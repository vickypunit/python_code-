""" WAP to search an item in a list print occurance index and also
 print occurance if item found,otherwise print item not found"""
 
nums=[45,78,32,85,12,47,80,35,32,40]
count=len(nums)
print("Number of items in a list:  ",count)

index_value=int(input("Enter a number find index for : "));
value=nums.index(index_value)
print("index place is : ",value)

search_value=int(input("Enter a number to search for : "));
result=nums.count(search_value)
print("search_value: ",result)
if result>0:
    print("Item found")
else:
    print("Item not found")























































































