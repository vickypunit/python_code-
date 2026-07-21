""" WAP to demonstrate the use of os.path .join() function in Python. """
import os
fpath=os.path .join("D:","punit python","punit day 1","p6.py")
with open(fpath,"r")as my_file:
    data=my_file.read()
    print(data)

