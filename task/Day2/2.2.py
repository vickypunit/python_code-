first=[8,5,3,6,3,9]
second=[8,5,3,8,6,3]
third=[]
for item in first:
    if item in second:
        third.append(item)
print(third)