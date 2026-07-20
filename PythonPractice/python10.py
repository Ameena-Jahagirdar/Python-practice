#combine multiple lists element by element(position)
a = [1,3,5]
b = [2,8,9]
print(list(zip(a,b))) # [(1, 2), (3, 8), (5, 9)]


name = 'ameena'
print(list(name))
 
 #str to int when the string contains only numbers
name_1 = '12'
print(int(name_1))

#str to float then int if str has decimal point
name_3 ='12.99'
print(float(name_3))
print(int(float(name_3)))

num_one = 5
num_two = 4
variable_total = sum([num_one, num_two])
print(variable_total)

variable_multiply = num_one * num_two
print(variable_multiply)
 
div = num_one / num_two
print(div)
mod = num_one % num_two
print(float(mod))
print(pow(num_one,num_two)) #num_one to the power of num_two

pi = 3.14
r = 30
area = pi*r*r
print(area)
circum = 2 * pi * r
print(circum)   
powe= r**4
print(powe)
x = 9
#x <<= 1   #multiply x by 2 and assign the result to x
x >>= 3   #divide x by 2 and assign the result to x
print(x)

