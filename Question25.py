# Python Program to store word frequencies
# from a text file into a dictionary
# and display top 5 most frequently used words

# Creating sample text file
file = open("sample.txt", "w")

file.write("Python is easy and Python is powerful.\n")
file.write("Python is popular for data science.\n")
file.write("Data science and Python go together.")

file.close()

# Opening file in read mode
file = open("sample.txt", "r")

# Reading file content
content = file.read().lower()

# Closing file
file.close()

# Removing punctuation marks
for ch in ",.!?;:-()[]{}'\"":
    content = content.replace(ch, "")

# Splitting words
words = content.split()

# Creating dictionary for frequency count
frequency = {}

# Counting frequencies
for word in words:

    if word in frequency:
        frequency[word] += 1

    else:
        frequency[word] = 1

# Sorting dictionary by frequency in descending order
sorted_words = sorted(frequency.items(),
                      key=lambda x: x[1],
                      reverse=True)

# Displaying top 5 words
print("Top 5 Most Frequently Used Words:\n")

for word, count in sorted_words[:5]:
    print(word, ":", count)

"""
Sample Output:

Top 5 Most Frequently Used Words:

python : 4
is : 3
and : 2
data : 2
science : 2
"""