quantity = int(input("Quantity: "))
if quantity*100>1000:
    print("Total cost:", quantity*90)
else:
    print ("Total cost", quantity*100)