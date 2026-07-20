'''While loop - It is used to execute a block of statements repeatedly until 
a given condition is satisfied.
Break and Continue- Break: We use break when we like to get out of or stop the loop.
Continue: We use continue to skip the current iteration and move to the next iteration of the loop.'''

#break statement
count = 0
while count < 5:
    print(count)
    count = count + 1
    if count == 3:
        break

#continue statement
count = 0
while count < 5:
    if count == 3:
        count += 1
        continue
    print(count)
    count = count + 1

'''For Loop-Loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string).'''

language = 'Python'
for letter in language:
    print(letter)

for i in range(len(language)):
    print(language[i])

#break statement
numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        break

#continue statementnumbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    print('Next number should be ', number + 1) if number != 5 else print("loop's end") # for short hand conditions need both if and else statements
print('outside the loop')

'''The Range Function-The range(start, end, step) takes three parameters: starting, ending and increment. 
By default it starts from 0 and the increment is 1.'''

lst = list(range(11))
print(lst)

lst = list(range(0,11,2))
print(lst) # [0, 2, 4, 6, 8, 10]

lst = list(range(11,0,-2))
print(lst) # [11,9,7,5,3,1]

#Nested For Loop We can write loops inside a loop.
# syntax





'''Exercises: Level 1
Iterate 0 to 10 using for loop, do the same using while loop.
Iterate 10 to 0 using for loop, do the same using while loop.
Write a loop that makes seven calls to print(), so we get on the output the following triangle:''' 

for i in range(11):
    print(i)

i = 0

while i<=10:
    print(i)
    i += 1

for i in range(10,-1,-1):
    print(i)

i = 10
while i >= 0:
    print(i)
    i -= 1

for i in range(1,8):
    print('*' * i)