""" WAP to increment conditions in items of an array by using numpy."""
import numpy as np
arr=np.array([23,78,12,74,30,42,41,56,30])
new_arr=arr[arr>30]
print("Items of array that are large from 30: ",new_arr)