h = int(input("Number of classes held: "))
a = int(input("Number of classes attended: "))
e = float(a*100/h)
if e>75:
    print ("Your attended is:", e, ", you can enter exam")
else:
    print ("Your attended is:", e, ", you can not enter exam")