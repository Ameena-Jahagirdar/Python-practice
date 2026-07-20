# Declaring the variable at the top first

a = 3 # a is a variable name and 3 is an integer data type
b = 2 # b is a variable name and 3 is an integer data type

# Arithmetic operations and assigning the result to a variable
total = a + b
diff = a - b
product = a * b
division = a / b
remainder = a % b
floor_division = a // b
exponential = a ** b

# I should have used sum instead of total but sum is a built-in function - try to avoid overriding built-in functions
print(total) # if you do not label your print with some string, you never know where the result is coming from
print('a + b = ', total)
print('a - b = ', diff)
print('a * b = ', product)
print('a / b = ', division)
print('a % b = ', remainder)
print('a // b = ', floor_division)
print('a ** b = ', exponential)

area = 3.14 * 5**2
print('area of circle = ', area)

print('True == True: ', True == True)
print('True == False: ', True == False)
print('False == False:', False == False)
x = 3
m = not(x<5 and x<10)
print('not(x<5 and x<10): ', m)

base = int(input('Enter base of traingle:'))
height =int(input('Enter the heightof the traingle:'))
print('Area of trangle = ', 0.5 * base * height)