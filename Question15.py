# Python Pandas Program to create and read employee data from CSV file
# and display department-wise average salary
# and highest salary employee

# Importing pandas library
import pandas as pd

# Creating employee data
data = {
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Rahul", "Simran", "Aman", "Priya", "Rohit"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 70000, 60000, 55000]
}

# Creating DataFrame
employee_df = pd.DataFrame(data)

# Saving DataFrame into CSV file
employee_df.to_csv("employees.csv", index=False)

# Reading CSV file
df = pd.read_csv("employees.csv")

# Displaying employee data
print("Employee Data:\n")
print(df)

# Calculating department-wise average salary
average_salary = df.groupby("Department")["Salary"].mean()

print("\nDepartment-wise Average Salary:\n")
print(average_salary)

# Finding employee with highest salary
highest_salary_employee = df.loc[df["Salary"].idxmax()]

print("\nHighest Salary Employee:\n")
print(highest_salary_employee)

"""
Sample Output:

Employee Data:

   Employee_ID    Name Department  Salary
0          101   Rahul         IT   50000
1          102  Simran         HR   45000
2          103    Aman         IT   70000
3          104   Priya    Finance   60000
4          105   Rohit         HR   55000

Department-wise Average Salary:

Department
Finance    60000.0
HR         50000.0
IT         60000.0
Name: Salary, dtype: float64

Highest Salary Employee:

Employee_ID      103
Name            Aman
Department        IT
Salary         70000
Name: 2, dtype: object
"""