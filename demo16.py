"""  WAP to print below pattern 
*
* *
* * *
* * * *
* * * 
* *
*
"""
""" # first part
row = 1
while row <= 4:
    col = 1
    while col <= row:
        print("*", end=" ")
        col =col+1
    print()
    row =row+1
#next part 
row = 3
while row >= 1:
    col = 1
    while col <= row:
        print("*", end=" ")
        col =col+1
    print()
    row=row-1 """
row=1
stop=0
while row<=7:
    col=1
    if row<=4:
        stop=row
    else:
        stop=stop-1
    while col<=stop:
        print("* ",end="")
        col+=1
    row+=1
    print()