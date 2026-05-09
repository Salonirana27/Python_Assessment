# Python Program to print pyramid pattern of numbers
# and calculate the sum of all numbers printed

# Taking number of rows from user
rows = int(input("Enter number of rows: "))

# Variable to store sum
total_sum = 0

print("\nNumber Pyramid:\n")

# Outer loop for rows
for i in range(1, rows + 1):

    # Printing spaces
    for space in range(rows - i):
        print(" ", end=" ")

    # Printing numbers
    for j in range(1, i + 1):
        print(j, end=" ")

        # Adding printed number to sum
        total_sum += j

    print()

# Displaying sum
print("\nSum of all numbers printed =", total_sum)

"""
Sample Input:
Enter number of rows: 5

Sample Output:

Number Pyramid:

        1
      1 2
    1 2 3
  1 2 3 4
1 2 3 4 5

Sum of all numbers printed = 35
"""