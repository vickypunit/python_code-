""" example of keys values and item"""
student= { "name": "John", "age": 20, "grade": 90 }
print(student.get("name"))
 # prints John
keys_list= student.keys()
Values_list=student.values()
print("values are in keys : ")
for i in keys_list:
    print(student.get(i))
