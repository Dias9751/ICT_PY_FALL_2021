from math import sqrt
a = int (input('Enter starting number:'))
b = int (input('Enter ending number:'))
cnt = 0
for i in range(a-1, b+1):
    for j in range (2, i+1):
        if i%j==0:
            cnt +=1

    if cnt > 1:
        cnt = 0
    else:
        print (i)
