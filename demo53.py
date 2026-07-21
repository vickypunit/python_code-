""" WAP to create a new file and write any 5 lines in that file.
read that 5 lines (string) from the user"""
file=open("test2.txt","w")
my_list=[]
for x in range(5):
    str=input("Enter a sentance:  ")
    my_list.append(str+"\n")
file.writelines(my_list)
file.close()
print("5 lines are written inside file. ")
