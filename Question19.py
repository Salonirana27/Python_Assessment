# Python Program to return factorial
# of only even numbers from a list

# Function to calculate factorial
def factorial(num):

    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact


# Function to find factorials of even numbers
def even_factorials(numbers):

    result = []

    for num in numbers:

        # Checking even number
        if num % 2 == 0:

            result.append(factorial(num))

    return result


# Taking input from user
numbers = list(map(int, input("Enter integers separated by space: ").split()))

# Function call
factorial_list = even_factorials(numbers)

# Displaying result
print("\nFactorials of Even Numbers:")
print(factorial_list)

"""
Sample Input:
Enter integers separated by space:
2 3 4 5 6

Sample Output:

Factorials of Even Numbers:
[2, 24, 720]
"""