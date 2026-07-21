""" USING array"""
import array
ar= array.array("i",[44,54,65,76,89,67]);
print("Orignal array: ",ar)
ar[3]=55
print("After inserting an item array is:  ",ar)
size=len(ar)
print(size)
print("Items of array:  ")
for x in range(size):
    print(ar[x])