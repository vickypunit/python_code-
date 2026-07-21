""" WAP to demonstrate a use of module"""
import demo50 as ar
num1=int(input("Enter a first number:  "))
num2=int(input("Enter a second number:  "))
op=input("Enter operator (+,-,*,/):  ") 
result=0
if op=="+":
    result=ar.add(num1,num2)
elif op=="-":
    result=ar.subtract(num1,num2)
elif op=="*":
    result=ar.multiply(num1,num2)    
elif op=="/":
    result=ar.divide(num1,num2) 
else:
    print("Invalid Operation")  
print("Result is :  ",result)                     