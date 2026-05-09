# Python Program to generate Fibonacci numbers up to N
# and store only even Fibonacci numbers in a list

# Function to generate Fibonacci series
def fibonacci_even_numbers(n):

    # Initial Fibonacci numbers
    a = 0
    b = 1

    # List to store even Fibonacci numbers
    even_fibonacci = []

    print("\nFibonacci Series:\n")

    # Generating Fibonacci numbers up to N
    while a <= n:

        print(a, end=" ")

        # Checking even Fibonacci numbers
        if a % 2 == 0:
            even_fibonacci.append(a)

        # Updating values
        temp = a + b
        a = b
        b = temp

    return even_fibonacci


# Taking input from user
n = int(input("Enter the value of N: "))

# Function call
even_list = fibonacci_even_numbers(n)

# Displaying even Fibonacci numbers
print("\n\nEven Fibonacci Numbers:")
print(even_list)

"""
Sample Input:
Enter the value of N: 50

Sample Output:

Fibonacci Series:

0 1 1 2 3 5 8 13 21 34

Even Fibonacci Numbers:
[0, 2, 8, 34]
"""