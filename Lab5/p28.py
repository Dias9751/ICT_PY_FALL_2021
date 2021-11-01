a = input()          #Exercise 8
b = float(input())
c = input()
d = float(input())
if a=='height (in meter):' and c=='weight (in kg):':
    BMI = '%.1f'%(d/b/b)
else:
    BMI= '%.1f'%(d/b/b*703)
print ('The BMI is', BMI)