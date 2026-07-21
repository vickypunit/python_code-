""" Create a function to print fibonacci series upto n terms.
0 1 1 2 3 5 8 13 21"""
def fibo(terms):
    first=0
    second=1
    if terms==1:
        print(first,end="  ")
    elif terms==2:
        print(first,"   ",second,end="  ")
    else:
        i=3
        print(first,"   ",second,end="  ")
        while i<=terms:
            third=first+second
            print(third,end=" ")
            first=second
            second=third
            i=i+1
num=int(input("enter a term:  "))
fibo(num)


