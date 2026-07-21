""" WAP to demonstrate the use of replace() ,count(), startswith()and endswith() function in string"""
my_str="Hello Everyone. My name is Punit Kumar.My first is Punit"
x=my_str.count("Punit")
print("No of occurance of Punit:  ",x)
res=my_str.startswith("Hello")
print("Result of startswith:  ",res)
res=my_str.endswith("Punit")
print("Result of endswith:  ",res)
result=my_str.replace("Punit","Vicky",1)
print("After replace string is:  ",result)