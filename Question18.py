# Python Program to count frequency of words
# from a paragraph using dictionary
# and display the most repeated word

# Taking paragraph input from user
paragraph = input("Enter a paragraph:\n")

# Converting paragraph to lowercase
paragraph = paragraph.lower()

# Removing punctuation marks
for ch in ",.!?;:-()[]{}'\"":
    paragraph = paragraph.replace(ch, "")

# Splitting paragraph into words
words = paragraph.split()

# Creating dictionary for word frequency
frequency = {}

# Counting frequency of each word
for word in words:

    if word in frequency:
        frequency[word] += 1

    else:
        frequency[word] = 1

# Displaying word frequencies
print("\nWord Frequencies:\n")

for word, count in frequency.items():
    print(word, ":", count)

# Finding most repeated word
most_repeated_word = ""
highest_frequency = 0

for word, count in frequency.items():

    if count > highest_frequency:
        highest_frequency = count
        most_repeated_word = word

# Displaying most repeated word
print("\nMost Repeated Word:")
print(most_repeated_word, "appeared", highest_frequency, "times")

"""
Sample Input:
Enter a paragraph:
Python is easy and Python is powerful and Python is popular.

Sample Output:

Word Frequencies:

python : 3
is : 3
easy : 1
and : 2
powerful : 1
popular : 1

Most Repeated Word:
python appeared 3 times
"""