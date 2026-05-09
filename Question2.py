# Python Program to calculate percentage,
# assign grades using nested if-else,
# and check scholarship eligibility

# Taking marks input from user
sub1 = float(input("Enter marks of Subject 1: "))
sub2 = float(input("Enter marks of Subject 2: "))
sub3 = float(input("Enter marks of Subject 3: "))
sub4 = float(input("Enter marks of Subject 4: "))
sub5 = float(input("Enter marks of Subject 5: "))

# Calculating total and percentage
total = sub1 + sub2 + sub3 + sub4 + sub5
percentage = total / 5

# Displaying percentage
print("\nTotal Marks =", total)
print("Percentage =", percentage, "%")

# Assigning grade using nested if-else
if percentage >= 90:
    grade = "A+"

    if percentage >= 95:
        scholarship = "Eligible for Full Scholarship"
    else:
        scholarship = "Eligible for Partial Scholarship"

else:
    if percentage >= 75:
        grade = "A"
        scholarship = "Eligible for Scholarship"

    else:
        if percentage >= 60:
            grade = "B"
            scholarship = "Not Eligible for Scholarship"

        else:
            if percentage >= 50:
                grade = "C"
                scholarship = "Not Eligible for Scholarship"

            else:
                grade = "Fail"
                scholarship = "Not Eligible for Scholarship"

# Displaying results
print("Grade =", grade)
print("Scholarship Status =", scholarship)

"""
Sample Input:
Enter marks of Subject 1: 85
Enter marks of Subject 2: 92
Enter marks of Subject 3: 88
Enter marks of Subject 4: 90
Enter marks of Subject 5: 95

Sample Output:

Total Marks = 450.0
Percentage = 90.0 %
Grade = A+
Scholarship Status = Eligible for Partial Scholarship
"""