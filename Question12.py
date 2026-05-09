# Python Calculator Program using Multiple Exception Blocks

try:

    # Taking input from user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Displaying operations
    print("\nSelect Operation")
    print("+  for Addition")
    print("-  for Subtraction")
    print("*  for Multiplication")
    print("/  for Division")

    operation = input("Enter operation: ")

    # Performing calculations
    if operation == "+":
        result = num1 + num2
        print("Result =", result)

    elif operation == "-":
        result = num1 - num2
        print("Result =", result)

    elif operation == "*":
        result = num1 * num2
        print("Result =", result)

    elif operation == "/":
        result = num1 / num2
        print("Result =", result)

    else:
        # Raising exception for invalid operation
        raise ValueError("Invalid Operation Entered")

# Exception for division by zero
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# Exception for invalid number input
except ValueError as e:
    print("Error:", e)

# General exception
except Exception as e:
    print("Unexpected Error:", e)

# Finally block
finally:
    print("\nCalculator Program Ended.")

"""
Sample Output 1:

Enter first number: 10
Enter second number: 2

Select Operation
+  for Addition
-  for Subtraction
*  for Multiplication
/  for Division

Enter operation: /

Result = 5.0

Calculator Program Ended.


Sample Output 2:

Enter first number: 10
Enter second number: 0
Enter operation: /

Error: Division by zero is not allowed.

Calculator Program Ended.


Sample Output 3:

Enter first number: abc

Error: could not convert string to float: 'abc'

Calculator Program Ended.
"""