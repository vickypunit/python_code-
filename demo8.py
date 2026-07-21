""" WAP to find max number from 3 number using nested if"""
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3=  int(input("Enter third number: "))
if num1 > num2:
    if num1 > num3:
        print("Max number is: ", num1)
    else:
        print("Max number is: ", num3)

else:
    if num2 > num3:
        print("Max number is: ", num2)
    else:
         print("Max number is: ", num3)
      