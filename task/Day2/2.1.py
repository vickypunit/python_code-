lst=[1,2,3,4,5]
print(lst)
add=int(input("Enter Item to add :"))
lst.append(add)
print("After add element new list :",lst)
remove=int(input("Enter elemt to remove from existing list "))
count=lst.count(remove)
if count>0:
    lst.remove(remove)
    print("After Remove element from list :",lst)
else:
    print("This item is not exist in the list")