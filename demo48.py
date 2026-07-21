""" Create a function to print table of an entered function."""
def table(nums):
    i=1
    while i<=10:
        print(nums*i)
        i=i+1

num=int(input("enter a number: "))
print("Table is: ")
table(num)        
