# Python Program to create a text file containing student marks,
# read the file, and display topper, average marks,
# and students scoring below average

# Creating and writing data into file
file = open("students.txt", "w")

n = int(input("Enter number of students: "))

for i in range(n):

    print("\nEnter details of Student", i + 1)

    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    # Writing data in file
    file.write(name + "," + str(marks) + "\n")

file.close()

# Reading file data
file = open("students.txt", "r")

students = []
total_marks = 0

for line in file:

    data = line.strip().split(",")

    name = data[0]
    marks = float(data[1])

    students.append((name, marks))

    total_marks += marks

file.close()

# Calculating average marks
average_marks = total_marks / len(students)

# Finding topper
topper = students[0]

for student in students:

    if student[1] > topper[1]:
        topper = student

# Displaying results
print("\n===== RESULT ANALYSIS =====")

print("\nTopper:")
print("Name  :", topper[0])
print("Marks :", topper[1])

print("\nAverage Marks =", average_marks)

print("\nStudents Scoring Below Average:\n")

for student in students:

    if student[1] < average_marks:
        print(student[0], ":", student[1])

"""
Sample Input:
Enter number of students: 3

Enter details of Student 1
Enter student name: Rahul
Enter marks: 85

Enter details of Student 2
Enter student name: Simran
Enter marks: 92

Enter details of Student 3
Enter student name: Aman
Enter marks: 70

Sample Output:

===== RESULT ANALYSIS =====

Topper:
Name  : Simran
Marks : 92.0

Average Marks = 82.33333333333333

Students Scoring Below Average:

Aman : 70.0
"""