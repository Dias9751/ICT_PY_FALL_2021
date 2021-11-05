my_str= input("size = ")
my_str2= input("add_pepperoni = ")
my_str3= input("extra_cheese =")
cnt=0
if my_str == 'S':
    cnt += 15
elif my_str == 'M':
    cnt += 20
else:
    cnt +=25
if my_str3 == 'Y':
    cnt += 1
if my_str2 == 'Y' and my_str == 'S':
    cnt += 2
elif my_str2 == 'Y' and my_str != 'S':
    cnt+= 3
print('Your final bill is: $',  cnt)
# print(help(str))