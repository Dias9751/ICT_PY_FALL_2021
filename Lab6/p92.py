string = input('description:')
summa = 0
cnt =0
cnt2= 0
for i in string:
    summa = summa +1
    if i == " " and cnt ==0:
        cnt = cnt+1
        cnt2 = summa
        if (summa+1)%2==0:
            print ('description:', string[0:summa])
    elif i==" " and cnt > 0:
        if (summa - cnt2-1)%2==0:
            print ('description:', string[cnt2:summa])
        cnt2 = summa
    else:
        continue