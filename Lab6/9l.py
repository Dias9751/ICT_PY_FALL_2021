my_str = "Dias bratan, kak ty?"
print (my_str[0:10:5])   # 0-10 арасында быр арып тастап жазады, 2 деген сан каждый  екыншы арыпты жаз деген соз
print (my_str[0:5:2])
# print (my_str[8:2:5])   бырыншы цифр екыншыден кышкентай болу керек, осылай жазуга болмайды
print (my_str[-3:5:2])
print (my_str[1::2])
print (my_str[::2])
print (my_str*3 '\n\n\n')

for item in my_str:
    print (item '\n\n\n')

if 'kak' in my_str:
    print ("YES")
else:
    print("NO")