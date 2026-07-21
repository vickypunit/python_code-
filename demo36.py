""" WAP to perform union and intersection on sets """
english_marks={89,67,34,60,23,49,90,87,85,50}
print("Marks in Enhlish :  ",english_marks)
hindi_marks={86,90,75,87,82,55,75,92,49}
print("Marks in Hindi :  ",hindi_marks)
my_union=english_marks.union(hindi_marks)
print("Union is :  ",str(my_union))
my_intersection=english_marks.intersection(hindi_marks)
print("Intersection is :  ",str(my_intersection))
