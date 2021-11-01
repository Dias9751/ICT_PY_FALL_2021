a = float (input('Enter the air temperature in (degrees Celsius): ')) #Exercise 7
b = float (input('Enter the wind speed (kilometer per hour): '))
if a>10 or b<4.8:
    print('Good weather')
else:
    c= '%.0f'%(13.12 + 0.6215*a - 11.37*b**0.16 + 0.3965*a*b**0.16)
    print ('Your Wind Chill Index:', c)