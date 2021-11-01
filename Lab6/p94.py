string1 = input('description: text: ')
string2 = input('             word: ')
x = string1.find(string2)
if x != -1:
    print('description: True')
else:
    print('description: False')