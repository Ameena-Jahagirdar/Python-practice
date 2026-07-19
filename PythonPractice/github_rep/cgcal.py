no_of_subjects = int(input("num of subjects: "))
total_credits = 0
total_credit_points = 0

for i in range(no_of_subjects):
    print(f"Subject {i+1}")

    credits = int(input(f"no of credits for subject {i+1}: "))
    cg = int(input(f"CG for subject {i+1}: "))

    total_credits += credits
    total_credit_points += credits * cg

cgpa = total_credit_points / total_credits

print("---Results---")
print("Total credits", total_credits)
print("CGPA", round(cgpa, 2))
























