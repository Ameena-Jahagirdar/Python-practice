#SELF WRITTEN
from statistics import mean

admins = {'Python':'anam',
          'C':'amaan'}


studentdict = {'azlan': [27,30,88],
               'zaid':[30,30,12],'amaan':[30,30,30]}
def addgrade():
    student = input('student name:')
    grade = int(input('grade:'))
    if student in studentdict:
        print('adding grade')
        studentdict[student].append(grade)
        print(studentdict)
    else: print('invalid student entered')
def removegrade():
    student = input('student name:')
    
    del studentdict[student]
    print(studentdict)
def avggrade():
    for eachstudent in studentdict:
        gradelist = studentdict[eachstudent]
        avggrade = mean(gradelist)
        print(eachstudent,'has avg grade of',avggrade)


def main():
    print('Welcome to open day')
    print('1.add student')
    print('2.remove student')
    print('3.avg')
    print('4.exit')

    action = input("What would you like to do today? (Enter a number): ")

    if action == '1':
      addgrade()
    elif action == '2':
      removegrade()
    elif action == '3':
      avggrade()
    elif action == '4':
      exit()
    else:
     print('Invalid input')

login = input('username: ')
key = input ('password:')
if login in admins:
    if admins[login] == key:
        print('valid')
        while True:
            main()
    else:
        print('invalid')