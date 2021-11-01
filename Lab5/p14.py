a1 = int (input())
a2 = int (input())
b1 = int (input())
b2 = int (input())
if b1==a1:
    print ("YES")
elif b2==a2:
    print ("YES")
elif b1==a1+1 and b2==a2+1:
    print ("YES")
elif b1==a1-1 and b2==a2+1:
    print ("YES")
elif b1==a1+1 and b2==a2-1:
    print ("YES")
elif b1==a1-1 and b2==a2-1:
    print ("YES")
else:
    print ("NO")