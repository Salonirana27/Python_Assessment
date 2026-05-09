# Python Program to read attendance data from CSV file
# and display students with attendance below 75%

# Importing pandas library
import pandas as pd

# Creating sample attendance data
data = {
    "Student_Name": ["Rahul", "Simran", "Aman", "Priya", "Rohit"],
    "Attendance_Percentage": [82, 68, 91, 72, 77]
}

# Creating DataFrame
attendance_df = pd.DataFrame(data)

# Saving DataFrame into CSV file
attendance_df.to_csv("attendance.csv", index=False)

# Reading CSV file
df = pd.read_csv("attendance.csv")

# Displaying attendance data
print("Student Attendance Data:\n")
print(df)

# Filtering students with attendance below 75%
low_attendance = df[df["Attendance_Percentage"] < 75]

# Displaying result
print("\nStudents with Attendance Below 75%:\n")
print(low_attendance)

"""
Sample Output:

Student Attendance Data:

  Student_Name  Attendance_Percentage
0       Rahul                     82
1      Simran                     68
2         Aman                    91
3        Priya                    72
4        Rohit                    77

Students with Attendance Below 75%:

  Student_Name  Attendance_Percentage
1      Simran                     68
3        Priya                    72
"""
