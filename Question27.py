# Python Program to store student names and courses in tuples
# and identify students enrolled in multiple courses

# Creating tuples
course1 = ("Rahul", "Simran", "Aman", "Priya")
course2 = ("Aman", "Rohit", "Priya", "Karan")
course3 = ("Simran", "Priya", "Neha", "Aman")

# Converting tuples into sets
set1 = set(course1)
set2 = set(course2)
set3 = set(course3)

# Finding students enrolled in multiple courses
multiple_courses = (set1 & set2) | (set2 & set3) | (set1 & set3)

# Displaying results
print("Students in Course 1:")
print(set1)

print("\nStudents in Course 2:")
print(set2)

print("\nStudents in Course 3:")
print(set3)

print("\nStudents enrolled in multiple courses:")
print(multiple_courses)

"""
Sample Output:

Students in Course 1:
{'Rahul', 'Priya', 'Simran', 'Aman'}

Students in Course 2:
{'Priya', 'Karan', 'Rohit', 'Aman'}

Students in Course 3:
{'Priya', 'Simran', 'Neha', 'Aman'}

Students enrolled in multiple courses:
{'Priya', 'Simran', 'Aman'}
"""