count=0
n=int(input("Enter The Number :"))
i=1
while i<=n:
	if n%i==0:
		count=count+1
	i=i+1
if count==2:
    print(n,"is Prime Number.")
else:
    print(n,"is not Prime Number.")
