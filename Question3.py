# Python Program to generate first N prime numbers
# and calculate their sum and average

# Taking input from user
n = int(input("Enter the value of N: "))

count = 0
num = 2
prime_sum = 0

print("\nFirst", n, "Prime Numbers are:\n")

# Loop until N prime numbers are found
while count < n:

    is_prime = True

    # Checking whether number is prime
    for i in range(2, num):

        if num % i == 0:
            is_prime = False
            break

    # If prime number found
    if is_prime:
        print(num, end=" ")
        prime_sum += num
        count += 1

    num += 1

# Calculating average
average = prime_sum / n

# Displaying results
print("\n\nSum of Prime Numbers =", prime_sum)
print("Average of Prime Numbers =", average)

"""
Sample Input:
Enter the value of N: 5

Sample Output:

First 5 Prime Numbers are:

2 3 5 7 11

Sum of Prime Numbers = 28
Average of Prime Numbers = 5.6
"""