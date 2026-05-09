# Python Program for Menu-Driven Mathematical Utility
# using functions for:
# Factorial, Prime Checking, and Armstrong Number Checking

# Function to calculate factorial
def factorial(num):

    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact


# Function to check prime number
def check_prime(num):

    if num <= 1:
        return False

    for i in range(2, num):

        if num % i == 0:
            return False

    return True


# Function to check Armstrong number
def check_armstrong(num):

    original_num = num
    digits = len(str(num))
    armstrong_sum = 0

    while num > 0:

        digit = num % 10
        armstrong_sum += digit ** digits
        num = num // 10

    return armstrong_sum == original_num


# Menu-driven loop
while True:

    print("\n===== MATHEMATICAL UTILITY MENU =====")
    print("1. Factorial")
    print("2. Prime Number Check")
    print("3. Armstrong Number Check")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    # Factorial option
    if choice == 1:

        number = int(input("Enter a number: "))

        print("Factorial =", factorial(number))

    # Prime check option
    elif choice == 2:

        number = int(input("Enter a number: "))

        if check_prime(number):
            print(number, "is a Prime Number.")

        else:
            print(number, "is NOT a Prime Number.")

    # Armstrong check option
    elif choice == 3:

        number = int(input("Enter a number: "))

        if check_armstrong(number):
            print(number, "is an Armstrong Number.")

        else:
            print(number, "is NOT an Armstrong Number.")

    # Exit option
    elif choice == 4:

        print("Exiting Program...")
        break

    # Invalid choice
    else:

        print("Invalid Choice. Please try again.")

"""
Sample Output:

===== MATHEMATICAL UTILITY MENU =====
1. Factorial
2. Prime Number Check
3. Armstrong Number Check
4. Exit

Enter your choice: 1
Enter a number: 5
Factorial = 120

Enter your choice: 2
Enter a number: 13
13 is a Prime Number.

Enter your choice: 3
Enter a number: 153
153 is an Armstrong Number.

Enter your choice: 4
Exiting Program...
"""