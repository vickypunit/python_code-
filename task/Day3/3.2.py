num1=float(input("Enter First Number :"))
num2=float(input("Enter Second Number :"))
num3=float(input("Enter Third Number :"))
if num1>num2 and num1>num3:
    print(num1,"is MAX Number.")
elif num2>num1 and num2>num3:
    print(num2,"is MAX Number.")
else:
    print(num3,"is MAX Number.")