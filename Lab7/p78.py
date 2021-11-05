person = int(input())
person2 = int(input())
person3 = int(input())
youngest = int(person)
oldest= int (person)
if youngest > person2:
    youngest = person2
if youngest > person3:
    youngest = person3
if oldest < person2:
    oldest = person2
if oldest < person3:
    oldest = person3
print ("Youngest:", youngest)
print ("Oldest:", oldest)
