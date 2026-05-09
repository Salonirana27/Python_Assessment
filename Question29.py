# Python Program to create a DataFrame containing
# student marks in multiple subjects,
# calculate total marks, percentage,
# and assign grades using apply() function

# Importing pandas library
import pandas as pd

# Creating student data
data = {
    "Name": ["Rahul", "Simran", "Aman", "Priya"],
    "Math": [85, 92, 76, 65],
    "Science": [78, 88, 80, 70],
    "English": [90, 95, 72, 60]
}

# Creating DataFrame
df = pd.DataFrame(data)

# Calculating total marks
df["Total"] = df[["Math", "Science", "English"]].sum(axis=1)

# Calculating percentage
df["Percentage"] = df["Total"] / 3

# Function to assign grade
def assign_grade(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 75:
        return "A"

    elif percentage >= 60:
        return "B"

    elif percentage >= 40:
        return "C"

    else:
        return "Fail"

# Applying grade function
df["Grade"] = df["Percentage"].apply(assign_grade)

# Displaying final DataFrame
print("Student Result DataFrame:\n")
print(df)

"""
Sample Output:

Student Result DataFrame:

     Name  Math  Science  English  Total  Percentage Grade
0  Rahul    85       78       90    253   84.333333     A
1 Simran    92       88       95    275   91.666667    A+
2   Aman    76       80       72    228   76.000000     A
3  Priya    65       70       60    195   65.000000     B
"""