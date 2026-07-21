""" WAP to create an arrray with 12 items.by using numpy find even and odd elements (itens)
of that array and save even items in another array-EAR .also save off items in another 
array-DAR. print items of all 3 arrays"""
import numpy as np
ARR=np.array([23,78,12,74,30,42,71,56,30,42,71,56])
EAR=ARR[ARR%2==0]
OAR=ARR[ARR%2!=0]
print("Origanl array: ",ARR)
print("Array of even items: ",EAR)
print("Array of odd items: ",OAR)
