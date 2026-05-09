# Python Program to store employee records in tuples
# and display employees whose salary is above average

# Empty list to store employee records
employees = []

# Taking number of employees
n = int(input("Enter number of employees: "))

# Taking employee details
for i in range(n):

    print("\nEnter details of Employee", i + 1)

    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    salary = float(input("Enter Salary: "))

    # Creating tuple
    employee = (emp_id, name, salary)

    # Adding tuple to list
    employees.append(employee)

# Calculating total salary
total_salary = 0

for emp in employees:
    total_salary += emp[2]

# Calculating average salary
average_salary = total_salary / n

# Displaying average salary
print("\nAverage Salary =", average_salary)

# Displaying employees with above average salary
print("\nEmployees having salary above average:\n")

for emp in employees:

    if emp[2] > average_salary:
        print("Employee ID :", emp[0])
        print("Name        :", emp[1])
        print("Salary      :", emp[2])
        print()

"""
Sample Input:
Enter number of employees: 3

Enter details of Employee 1
Enter Employee ID: 101
Enter Employee Name: Rahul
Enter Salary: 30000

Enter details of Employee 2
Enter Employee ID: 102
Enter Employee Name: Simran
Enter Salary: 50000

Enter details of Employee 3
Enter Employee ID: 103
Enter Employee Name: Aman
Enter Salary: 40000

Sample Output:

Average Salary = 40000.0

Employees having salary above average:

Employee ID : 102
Name        : Simran
Salary      : 50000.0
"""
