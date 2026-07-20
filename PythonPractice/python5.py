from statistics import mean

# Admin login details
admins = {
    "Python": "Pass123",
    "user2": "Pass2"
}

# Student grades dictionary
studentDict = {
    "Jeff": [79, 88, 93],
    "Atex": [92, 97, 99],
    "San": [89, 92, 90]
}

# Enter grades
def enter_grades():
    name = input("Student Name: ")
    grade = int(input("Grade: "))

    if name in studentDict:
        print("Adding grade...")
        studentDict[name].append(grade)
    else:
        print("Student does not exist.")

    print(studentDict)

# Remove student
def remove_student():
    name = input("What student to remove? ")

    if name in studentDict:
        print("Removing student...")
        del studentDict[name]
    else:
        print("Student not found.")

    print(studentDict)

# Student averages
def student_avgs():
    for student in studentDict:
        avg = mean(studentDict[student])
        print(student, "has an average grade of", avg)

# Main menu
def main():
    print("\nWelcome to Grade Central")
    print("1 - Enter Grade")
    print("2 - Remove Student")
    print("3 - Student Averages")
    print("4 - Exit")

    action = input("What would you like to do today? (Enter a number): ")

    if action == "1":
        enter_grades()
    elif action == "2":
        remove_student()
    elif action == "3":
        student_avgs()
    elif action == "4":
        print("Exiting program...")
        exit()
    else:
        print("No valid choice, try again.")

# Login system
login = input("Username: ")
password = input("Password: ")

if login in admins:
    if admins[login] == password:
        print("Welcome,", login)
        while True:
            main()
    else:
        print("Invalid password.")
else:
    print("Invalid username.")
