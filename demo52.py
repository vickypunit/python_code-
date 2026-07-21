""" WAP to create a file and write some data on that file."""
my_file=open("test1.txt","w")
my_file.write("Welcome to file handlling in python")
my_file.close()
print("File created and data save successfully")