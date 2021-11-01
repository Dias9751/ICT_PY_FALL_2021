seconds = int(input('Enter number of seconds:'))
cnt=0
while seconds>86400:
    seconds -= 86400
    cnt +=1
days = cnt 
cnt=0
while seconds>3600:
    seconds -=3600
    cnt +=1
hours = cnt 
cnt = 0
while seconds>60:
    seconds -=60
    cnt+=1
print ('The duration is:', days,':',hours,':',cnt,':',seconds)