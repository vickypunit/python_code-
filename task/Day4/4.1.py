import currencycon as cu
amount=int(input("Enter Amouunt :"))
option=input("Enter Option (rupe / doll) :")
if option=="rupe":
    print("Convert Rupees to Dollar :",cu.rtod(amount))
elif option=="doll":
    print("Convert Dollar to Rupees :",cu.dtor(amount))
else:
    print("Enter Correct Option")