""" WAP to read a data from an existing file and print that data."""
my_file=open("test2.txt","r")
data=my_file.read()
print(data)
my_file.close()