# wap to demonstrate the use of split(),isalpha(),isdigits(),isalnum(),title()and capitalize() function in string.
sent="I am proud to be an Indian."
print("Original sentence: ",sent)
words_list=sent.split(" ")
print("List of words: ",words_list)
r=sent.isalpha()
print("Result of isalpha(): ",r)
str=" 100045"
s=str.strip()
print("Result of strip() in str: ",s)
r=s.isdigit()
print("Result of isdigits(): ",r)
r=sent.isalnum()
print(" Result of isalnum(): ",r)
x=sent.title()
print("Result of title() is: ",x)
x=sent.capitalize()
print("Result of capitalize: ",x)