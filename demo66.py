""" Example of soeted function."""
students=[{"rno":4,"name":"Ramesh","age":20},
          {"rno":2,"name":"Swati","age":22},
          {"rno":7,"name":"Punit","age":23},
          {"rno":5,"name":"Shalini","age":20}];
sorted_students=sorted( students,key=lambda item:item["name"])
for student in sorted_students:
    print( student["rno"],student["name"],student["age"])