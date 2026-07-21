""" WAP to read a sentance from the user and search a word on that  sentance
also read search word from the user. print approprite message """
sent=input("Enter a sentance:  ")
search_word=input("Enter a word to search :  ")
r=sent.find(search_word)
if r>=0:
    print("The word: ",search_word,"is in the sentance at index:  ",r)
else:
    print("The word: ",search_word,"is not in the sentance.")    