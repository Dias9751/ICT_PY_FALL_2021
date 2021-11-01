a = int (input('Temperature value in degree Celsius: ')) #Exercise 6
fahrenheit = '%.2f'%(a*1.8+32)
kelvin = '%.2f'%(a+273.15)
print ('The', a ,'degree Celsius is equal to:', fahrenheit + ' Fahrenheit')
print ('The', a ,'degree Celsius is equal to:', kelvin + ' Kelvin')