# Python Program to count uppercase letters, lowercase letters,
# digits, spaces, and special characters in a paragraph
# and display the result in descending order based on frequency

# Taking paragraph input from user
paragraph = input("Enter a paragraph:\n")

# Initializing counters
uppercase = 0
lowercase = 0
digits = 0
spaces = 0
special = 0

# Checking each character
for ch in paragraph:

    if ch.isupper():
        uppercase += 1

    elif ch.islower():
        lowercase += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

# Storing results in dictionary
result = {
    "Lowercase Letters": lowercase,
    "Uppercase Letters": uppercase,
    "Digits": digits,
    "Spaces": spaces,
    "Special Characters": special
}

# Sorting dictionary in descending order based on frequency
sorted_result = sorted(result.items(), key=lambda x: x[1], reverse=True)

# Displaying output
print("\nCharacter Frequency in Descending Order:\n")

for category, count in sorted_result:
    print(category, ":", count)

"""
 Output
 
Enter a paragraph:
Hello World! Python123 @2025        

Character Frequency in Descending Order:

Lowercase Letters : 13
Digits : 7
Uppercase Letters : 3
Spaces : 3
Special Characters : 2
"""