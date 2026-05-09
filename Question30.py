# Python NumPy Program to perform
# matrix addition, subtraction,
# multiplication, and inverse operations

# Importing NumPy library
import numpy as np

# Creating first matrix
matrix1 = np.array([
    [1, 2],
    [3, 4]
])

# Creating second matrix
matrix2 = np.array([
    [5, 6],
    [7, 8]
])

# Displaying matrices
print("Matrix 1:\n")
print(matrix1)

print("\nMatrix 2:\n")
print(matrix2)

# Matrix Addition
addition = matrix1 + matrix2

print("\nMatrix Addition:\n")
print(addition)

# Matrix Subtraction
subtraction = matrix1 - matrix2

print("\nMatrix Subtraction:\n")
print(subtraction)

# Matrix Multiplication
multiplication = np.dot(matrix1, matrix2)

print("\nMatrix Multiplication:\n")
print(multiplication)

# Matrix Inverse
inverse_matrix1 = np.linalg.inv(matrix1)

print("\nInverse of Matrix 1:\n")
print(inverse_matrix1)

inverse_matrix2 = np.linalg.inv(matrix2)

print("\nInverse of Matrix 2:\n")
print(inverse_matrix2)

"""
Sample Output:

Matrix 1:

[[1 2]
 [3 4]]

Matrix 2:

[[5 6]
 [7 8]]

Matrix Addition:

[[ 6  8]
 [10 12]]

Matrix Subtraction:

[[-4 -4]
 [-4 -4]]

Matrix Multiplication:

[[19 22]
 [43 50]]

Inverse of Matrix 1:

[[-2.   1. ]
 [ 1.5 -0.5]]

Inverse of Matrix 2:

[[-4.   3. ]
 [ 3.5 -2.5]]
"""