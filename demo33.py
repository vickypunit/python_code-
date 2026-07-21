""" WAP to add an item in dictionary """
product={"pid":101, "pname":"Laptop" ,"uprice":56700}
print("Printing Original Dictionary : ",product)
product.update({"quantity":10}) #add new item 
print("after adding an item  Dictionary  is: ",product)
product.update({"pname":"HP Laptop"})
print("after update an item  Dictionary  is: ",product)
#product["totalprice"]=567000
product["totalprice"]=product.get("uprice")*product.get("quantity")
print("after adding an item  Dictionary  is: ",product)

