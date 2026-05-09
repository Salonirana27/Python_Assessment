# Python Program to handle file not found error
# and count total words, lines, and characters in a text file

try:

    # Creating sample text file
    file = open("sample.txt", "w")

    file.write("Python is easy to learn.\n")
    file.write("File handling is important in Python.\n")
    file.write("This is a sample text file.")

    file.close()

    # Opening file in read mode
    file = open("sample.txt", "r")

    # Reading complete file content
    content = file.read()

    # Counting characters
    total_characters = len(content)

    # Counting words
    total_words = len(content.split())

    # Counting lines
    file.seek(0)
    total_lines = len(file.readlines())

    # Closing file
    file.close()

    # Displaying results
    print("File Analysis:\n")

    print("Total Lines      =", total_lines)
    print("Total Words      =", total_words)
    print("Total Characters =", total_characters)

# Handling file not found error
except FileNotFoundError:

    print("Error: File not found.")

# Handling other errors
except Exception as e:

    print("An error occurred:", e)

"""
Sample Output:

File Analysis:

Total Lines      = 3
Total Words      = 17
Total Characters = 90
"""