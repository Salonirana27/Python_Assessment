# Python Program for division using functions
# and exception handling

# Function for division
def divide_numbers(a, b):

    result = a / b

    return result


try:

    # Taking input from user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Function call
    answer = divide_numbers(num1, num2)

    # Displaying result
    print("\nDivision Result =", answer)

# Handling division by zero
except ZeroDivisionError:

    print("\nError: Division by zero is not allowed.")

# Handling invalid input
except ValueError:

    print("\nError: Please enter valid numeric values.")

# Handling other errors
except Exception as e:

    print("\nAn unexpected error occurred:", e)

"""
Sample Output 1:

Enter first number: 20
Enter second number: 5

Division Result = 4.0


Sample Output 2:

Enter first number: 10
Enter second number: 0

Error: Division by zero is not allowed.


Sample Output 3:

Enter first number: abc

Error: Please enter valid numeric values.
"""