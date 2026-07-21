""" WAP to add an at the end of the list .
also add another item at index 4, remove the index 2 from the list"""

nums=[45,78,32,85,12,47,80,35,32,40]
nums.append(90)
print(nums)
nums.insert(4, 60)
print(nums)
nums.pop(2)
print(nums)
