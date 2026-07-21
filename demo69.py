""" WAP to demonstrate the use of array slicing."""
import numpy as np
arr=np.array([45,32,12,67,89,4,26,79,41,10])
new_arr=arr[2:7] #items from index 2 to 6.
print(new_arr)
nums=arr[0:8:2] # items from 0 to 7 index with index increment of 2.
print(nums)
x=arr[3:] # all items from third index.
print(x)
y=arr[:5] # all items from o to 4 index.
print(y)