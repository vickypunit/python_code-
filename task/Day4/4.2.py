import  myutil as my
num1=int(input("Enter First Number :"))
num2=int(input("Enter Second Number :"))
option=input("Choose The Option (+/MAX) :")
if option=="+":
    print("Addition is :",my.add(num1,num2))
elif option=="MAX":
    print("MAX is :",my.greatest(num1,num2))
else:
    print("Choose Correct Option.")