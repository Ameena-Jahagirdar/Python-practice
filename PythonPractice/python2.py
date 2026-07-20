#for loop
cities=["Benglore","Mysore","hyd"]
for city in cities:
    print(city)

name = "Ameena"
for letter in name:
    print(letter)
for index, letter in enumerate(name):
    print((index+1)*letter)


#enumerate function
l =[1,22,13]
for index,num in enumerate(l):
    print(f"{num} is in {index}th index")