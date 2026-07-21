""" WAP to search an item in tuple."""
nums=(45,78,32,85,12,47,80,35,32,40)
search_value=int(input("Enter a number to search: "))
result=search_value in nums
if result==True:
    print("found")
else:
    print("Not found")    