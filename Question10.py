# Python Program to check whether a string is a palindrome
# after removing spaces, punctuation marks,
# and converting all characters to lowercase

# Importing string module
import string

# Taking input from user
text = input("Enter a string: ")

# Converting string to lowercase
text = text.lower()

# Removing spaces and punctuation marks
cleaned_text = ""

for ch in text:

    if ch.isalnum():
        cleaned_text += ch

# Checking palindrome
if cleaned_text == cleaned_text[::-1]:

    print("\nThe given string is a Palindrome.")

else:

    print("\nThe given string is NOT a Palindrome.")

"""
Sample Input:
Enter a string:
A man, a plan, a canal: Panama

Sample Output:

The given string is a Palindrome.
"""