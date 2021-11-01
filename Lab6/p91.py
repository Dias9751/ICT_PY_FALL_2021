my_str= input("description: ")
i_th = int(input('Please inter i-th element in string to remove it.'))
my_str2 = my_str[0:i_th] + my_str[i_th+1: -1] + my_str[-1]
print('description: ', my_str2)
# print(help(str))