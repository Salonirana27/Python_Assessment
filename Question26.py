# Python Program to separate vowels and consonants
# from a sentence and store them in different lists

# Taking sentence input from user
sentence = input("Enter a sentence: ")

# Converting sentence to lowercase
sentence = sentence.lower()

# Lists to store vowels and consonants
vowels_list = []
consonants_list = []

# String of vowels
vowels = "aeiou"

# Checking each character
for ch in sentence:

    # Checking alphabet only
    if ch.isalpha():

        # Checking vowels
        if ch in vowels:
            vowels_list.append(ch)

        # Otherwise consonant
        else:
            consonants_list.append(ch)

# Displaying results
print("\nVowels:")
print(vowels_list)

print("\nConsonants:")
print(consonants_list)

"""
Sample Input:
Enter a sentence:
Python Programming

Sample Output:

Vowels:
['o', 'o', 'a', 'i']

Consonants:
['p', 'y', 't', 'h', 'n', 'p', 'r', 'g', 'r', 'm', 'm', 'n', 'g']
"""