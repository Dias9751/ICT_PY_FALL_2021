my_str = 'How are you doing'
my_list = my_str.split(' ')
print(my_list)

my_str2 = 'How, are, you, doing'
my_split = my_str2.split(', ') # утырды алып тастап жазады
print(my_split)

new_str = ' '.join(my_split)
print( new_str)

new_str2 = ' '.join(my_str)
print(new_str2)

my_str2 = "%s, Dias" % new_str2
print(my_str2)

var=3.578954
my_str3 = "it is {:0.4f}".format(var)
print(my_str3)