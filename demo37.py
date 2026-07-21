""" WAP to cdemonstrate the use of set difference ,subset and superset"""
my_set1={56,78,90,32,45,76,73,20,50,55,38}
my_set2={89,85,32,55,90}
print("Item in set1 :    ",str(my_set1))
print("Item in set2 :    ",str(my_set2))
#set_difference=my_set1-my_set2
#print("Difference is :    ",set_difference)
set_diff=my_set1.difference(my_set2)
print("Difference is :    ",str(set_diff))
r=my_set1.issubset(my_set2)
msg=" my_set1 is subset of my_set2" if r==True else "my_set1 is not subset of my_set2"
print(msg)