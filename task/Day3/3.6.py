print("(A)")
num=1
while num<=5:
    x=1
    while x<=num:
        print(num,end=" ")
        x=x+1
    num=num+1
    print()

print()
print("(B)")
row=65
while row<=69:
    col=65
    while col<=134-row:
        print(chr(col),end=" ")
        col=col+1
    row=row+1
    print()

print()
print("(C)")
r=1
while r<=5:
    s=1
    while s<=5-r:
        print(end=" ")
        s=s+1
    c=1
    while c<=r:
        print("*",end=" ")
        c=c+1
    print()
    r=r+1
    