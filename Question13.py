# Python NumPy Program to create a 5x5 matrix
# with random integers and calculate:
# Row-wise Sum, Column-wise Sum,
# Transpose, and Determinant

# Importing NumPy library
import numpy as np

# Generating 5x5 matrix with random integers from 1 to 50
matrix = np.random.randint(1, 51, (5, 5))

# Displaying matrix
print("Original 5x5 Matrix:\n")
print(matrix)

# Calculating row-wise sum
row_sum = np.sum(matrix, axis=1)

# Calculating column-wise sum
column_sum = np.sum(matrix, axis=0)

# Finding transpose
transpose_matrix = matrix.T

# Finding determinant
determinant = np.linalg.det(matrix)

# Displaying results
print("\nRow-wise Sum:")
print(row_sum)

print("\nColumn-wise Sum:")
print(column_sum)

print("\nTranspose of Matrix:")
print(transpose_matrix)

print("\nDeterminant of Matrix:")
print(determinant)

"""
Sample Output:

Original 5x5 Matrix:

[[12 45 23 10  8]
 [ 7 34 15 42 18]
 [25 11 30  9 16]
 [40 22  5 17 29]
 [14 33 27 19 50]]

Row-wise Sum:
[ 98 116  91 113 143]

Column-wise Sum:
[ 98 145 100  97 121]

Transpose of Matrix:
[[12  7 25 40 14]
 [45 34 11 22 33]
 [23 15 30  5 27]
 [10 42  9 17 19]
 [ 8 18 16 29 50]]

Determinant of Matrix:
-10078433.999999998
"""