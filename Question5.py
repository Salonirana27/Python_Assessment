# Python Program to find second largest
# and second smallest element in a list
# without using built-in sorting functions

# Function definition
def find_second_elements(numbers):

    # Removing duplicate values
    unique_numbers = list(set(numbers))

    # Checking list size
    if len(unique_numbers) < 2:
        return "List must contain at least two different elements."

    # Initializing values
    smallest = largest = unique_numbers[0]
    second_smallest = float('inf')
    second_largest = float('-inf')

    # Finding largest and smallest
    for num in unique_numbers:

        if num > largest:
            second_largest = largest
            largest = num

        elif num > second_largest and num != largest:
            second_largest = num

        if num < smallest:
            second_smallest = smallest
            smallest = num

        elif num < second_smallest and num != smallest:
            second_smallest = num

    return second_smallest, second_largest


# Taking input from user
numbers = list(map(int, input("Enter integers separated by space: ").split()))

# Function call
result = find_second_elements(numbers)

# Displaying output
if type(result) == tuple:
    print("\nSecond Smallest Element =", result[0])
    print("Second Largest Element =", result[1])

else:
    print(result)

"""
Sample Input:
Enter integers separated by space:
10 5 8 20 15 2

Sample Output:

Second Smallest Element = 5
Second Largest Element = 15
"""