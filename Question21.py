# Python Program to generate a NumPy array of student marks
# and convert it into a Pandas DataFrame.
# Display highest marks, average marks,
# and subject-wise statistics.

# Importing libraries
import numpy as np
import pandas as pd

# Generating random marks for 5 students and 3 subjects
# Marks range from 40 to 100
marks = np.random.randint(40, 101, (5, 3))

# Creating DataFrame
df = pd.DataFrame(
    marks,
    columns=["Math", "Science", "English"],
    index=["Student1", "Student2", "Student3", "Student4", "Student5"]
)

# Displaying DataFrame
print("Student Marks DataFrame:\n")
print(df)

# Finding highest marks
highest_marks = df.max()

# Finding average marks
average_marks = df.mean()

# Displaying highest marks
print("\nHighest Marks in Each Subject:\n")
print(highest_marks)

# Displaying average marks
print("\nAverage Marks in Each Subject:\n")
print(average_marks)

# Displaying subject-wise statistics
print("\nSubject-wise Statistics:\n")
print(df.describe())

"""
Sample Output:

Student Marks DataFrame:

          Math  Science  English
Student1    85       90       78
Student2    67       88       92
Student3    95       76       81
Student4    72       69       85
Student5    89       94       91

Highest Marks in Each Subject:

Math       95
Science    94
English    92
dtype: int32

Average Marks in Each Subject:

Math       81.6
Science    83.4
English    85.4
dtype: float64

Subject-wise Statistics:

            Math    Science    English
count   5.000000   5.000000   5.000000
mean   81.600000  83.400000  85.400000
std    11.238327  10.430723   5.683309
min    67.000000  69.000000  78.000000
25%    72.000000  76.000000  81.000000
50%    85.000000  88.000000  85.000000
75%    89.000000  90.000000  91.000000
max    95.000000  94.000000  92.000000
"""