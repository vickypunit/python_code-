""" WAP to demonstrate the use of nested loop in python to print table of 2 to 20 numbers"""
num=2
while num<=20:

    x=1
    while x<=10:
        t=num*x
        print(t,end="   ")
        x=x+1
    num=num+1
    print()
    