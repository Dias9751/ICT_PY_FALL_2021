days = int (input('Enter number of Days:'))
hours = int(input('Enter number of Hours:'))
minutes = int (input('Enter number of Minutes:'))
seconds = int (input('Enter number of Seconds:'))
general_seconds = days*86400 + hours*3600 + minutes*60 + seconds
print('Total number of seconds:', general_seconds)