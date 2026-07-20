#built in functions (commonly used) rint(), len(), type(), int(), float(), str(), input(), list(), dict(), min(), max(), sum(), sorted(), open(), file(), help(), and dir().
print("Hello, World!")  # Output: Hello, World!
x = len("hello world")  # Output: 11
print(x)
y = str(10)
print(y)
m = int('10')
print(m)
z =float(10)
print(z)
uu = 2, 9, 10
print(max(uu))
print(sum(uu))
print("1st name:",x)
print("Max num is:",max(uu))
first_name = 'Ameena'
name_list =list(first_name)
print(name_list)
name_tuple =tuple(first_name)
print(name_tuple)


'''nside 30DaysOfPython create a folder called day_2. Inside this folder create a file named variables.py
Write a python comment saying 'Day 2: 30 Days of python programming'
Declare a first name variable and assign a value to it
Declare a last name variable and assign a value to it
Declare a full name variable and assign a value to it
Declare a country variable and assign a value to it
Declare a city variable and assign a value to it
Declare an age variable and assign a value to it
Declare a year variable and assign a value to it
Declare a variable is_married and assign a value to it
Declare a variable is_true and assign a value to it
Declare a variable is_light_on and assign a value to it
Declare multiple variable on one line'''
_first = 'ameena'
_last = 'jahagirdar'
full_name = _first +' '+_last
print(full_name)

country = 'India'
city = 'Bangalore'
age = 25
year = 2023
is_married = False
is_true = True
is_light_on = True
x, _name, z = 1,'ameena',4  #multiple variable in one line assignment
print(x,_name,z)