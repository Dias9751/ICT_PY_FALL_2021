year = int(input())
if year % 4== 0:
    if year% 100 !=0:
        print("Leap yer")
    elif year %100 ==0:
        if year % 400 ==0:
            print ("Leap yer")
        else:
            print ("Not Leap yer")
else:
    print ("Not Leap yer")