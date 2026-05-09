# Python Program to calculate sum of digits
# using recursive and iterative approaches

# Recursive Function
def recursive_sum(num):

    # Base condition
    if num == 0:
        return 0

    else:
        return (num % 10) + recursive_sum(num // 10)


# Iterative Function
def iterative_sum(num):

    total = 0

    while num > 0:

        digit = num % 10

        total += digit

        num = num // 10

    return total


# Taking input from user
number = int(input("Enter a number: "))

# Function calls
recursive_result = recursive_sum(number)

iterative_result = iterative_sum(number)

# Displaying results
print("\nSum of digits using Recursive Approach =", recursive_result)

print("Sum of digits using Iterative Approach =", iterative_result)

# Comparing results
if recursive_result == iterative_result:

    print("\nBoth approaches give the same result.")

else:

    print("\nResults are different.")

"""
Sample Input:
Enter a number: 12345

Sample Output:

Sum of digits using Recursive Approach = 15
Sum of digits using Iterative Approach = 15

Both approaches give the same result.
"""