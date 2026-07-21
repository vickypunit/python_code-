original_list=[23,15,28,53,20,23]
new_list=[]
for item in original_list:
    if original_list.count(item)==1:
        new_list.append(item)
print(new_list)

new_list.sort()
x=len(new_list)
print("MIN of list :",new_list[0])
print("MAX of list :",new_list[x-1])