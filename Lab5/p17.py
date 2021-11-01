a1 = int (input())
a2 = int (input())
b1 = int (input())
b2 = int (input())
c1 = abs(b1-a1)
c2 = abs(b2-a2)
print (c1, ' ', c2)
if c1==2:
    if c2==1:
        print ("YES")
    else:
        print ("NO")
elif c1==1:
    if c2==2:
        print ("YES")
    else:
        print ("NO")
else:
    print ("NO")