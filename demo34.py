""" WAP to create a static dictionary with some key values.
delete an item from the dictionary by using pop and del .
clear the items of dictionary ,delete the entire dictionary"""
product={"pid":101, "pname":"Laptop" ,"uprice":56700}
product.pop("pname")
print("Dictonary after POP :  ",product)
del product["pid"]
print("Dictonary after DEL :  ",product)
product.clear()
print("Dictonary after all delete :  ",product)

