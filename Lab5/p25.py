a = int(input())       #Exercise 5
b = '%.2f'%(a*0.04 +a)
print ('After 1 year: $' + b)
b= a*0.04 +a
c = '%.2f'%(b*0.04 +b)
print ('After 2 year: $' + c)
c = b*0.04 +b
d = '%.2f'%(c*0.04 +c)
print ('After 3 year: $' + d)