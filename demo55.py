""" WAP to read names of 7 persons from a text file .replace 5th name from new name 
- Rahul Shukla .also replace name- Ramesh from name Ramu """

my_file=open("name.txt","r")
new_content=" "
for x in range(7):
    r=my_file.readline()
    if x==4:
        new_content=new_content+"Rahul Shukla\n"
    else:
     new_content=new_content+r

my_file.close()
my_file=open("name.txt","w")
new_content=new_content.replace("Ramesh","Ramu")
my_file.write(new_content) 
my_file.close()

