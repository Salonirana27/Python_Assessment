# Python Program to check whether numbers
# entered by the user are Armstrong numbers

# Taking number of inputs from user
n = int(input("Enter how many numbers you want to check: "))

# Loop for multiple numbers
for i in range(n):

    # Taking number input
    num = int(input("\nEnter a number: "))

    # Storing original number
    original_num = num

    # Counting digits
    digits = len(str(num))

    # Calculating Armstrong sum
    armstrong_sum = 0

    while num > 0:

        digit = num % 10

        armstrong_sum += digit ** digits

        num = num // 10

    # Checking Armstrong number
    if armstrong_sum == original_num:

        print(original_num, "is an Armstrong Number.")

    else:

        print(original_num, "is NOT an Armstrong Number.")

"""
output:
Enter how many numbers you want to check: 3

Enter a number: 153
153 is an Armstrong Number.

Enter a number: 123
123 is NOT an Armstrong Number.

Enter a number: 370
370 is an Armstrong Number.
"""