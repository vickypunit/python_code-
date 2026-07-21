""" WAP to demonstrate the use of array slicing in 2-D array."""
import numpy as np
my_arr=np.array([[34,21,56,78],
                 [12,78,55,22],
                 [90,14,35,23],
                 [6,8,15,20],
                 [1,2,3,4]])
print("Origanl array: ",my_arr)
new_arr=my_arr[1:3,2:4]
print("New array: ",new_arr)
arr=my_arr[0:3,1:4]
print("Sliced array: ",arr)

