""" create  a function that will print sum of all items of a list """
def listsum(mylist):
    sum=0
    list_size=len(mylist)
    for i in range(list_size):
        sum=sum+mylist[i]
    print("Sum of all Items of list: ",sum)    

nums=[45,54,67,89,87,65,34,54]
listsum(nums); #calling of function    
       
