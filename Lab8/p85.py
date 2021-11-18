x = int (input('Enter number of terms: '))
a = 0
b = 1
cnt =0
while x>0:
    if cnt ==0:
        print (a, end = ' ')
    elif cnt == 1:
        print (b, end = ' ')
    else:
        print (a+b, end = ' ')
        c = a
        a = b
        b= a + c

    cnt +=1
    x -= 1