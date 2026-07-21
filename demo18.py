""" WAP to print below pattern 
A B C D E 
A B C D
A B C
A B
A
"""
"""
x=5
while x>0:
    y=0
    while y<x:
        print( chr(65+y), end=" ")
        y+=1
    print()
    x-=1
"""
row=1
while row <=5:
    col=1
    while col<=6-row:
        ch=chr(col+64)
        print(ch,end=" ")
        col+=1
    row+=1
    print()


