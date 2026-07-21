""" WAP to perform vectarized operactions in array using numpy.
vectorize operations : Element wise operation(+,-,*,/,**)"""
import numpy as np
arr1=np.array([1,2,3,4,5,6])
arr2=np.array([5,2,8,10,15,2])
print("Add of two arrays: ", arr1 + arr2)
print("Subtraction of two arrays: ", arr1 - arr2)
print("Multiplication of two arrays: ", arr1 * arr2)
print("Division of two arrays: ", arr1 / arr2)
print("Exponentiation of two arrays: ", arr1 ** arr2)
