# Python Program to validate user age
# for voting eligibility and handle
# invalid numeric and non-numeric inputs

try:

    # Taking age input from user
    age = int(input("Enter your age: "))

    # Checking negative age
    if age < 0:

        print("Invalid age. Age cannot be negative.")

    # Checking voting eligibility
    elif age >= 18:

        print("You are eligible to vote.")

    else:

        print("You are NOT eligible to vote.")

# Handling non-numeric input
except ValueError:

    print("Invalid input. Please enter numeric value only.")

# Handling other unexpected errors
except Exception as e:

    print("An error occurred:", e)

"""
Sample Output 1:

Enter your age: 21
You are eligible to vote.


Sample Output 2:

Enter your age: 15
You are NOT eligible to vote.


Sample Output 3:

Enter your age: -5
Invalid age. Age cannot be negative.


Sample Output 4:

Enter your age: abc
Invalid input. Please enter numeric value only.
"""