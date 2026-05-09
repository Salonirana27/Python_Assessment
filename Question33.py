# Python Program to copy contents from one file
# to another file and display total number of words copied

try:

    # Creating source file
    source_file = open("source.txt", "w")

    source_file.write("Python is easy to learn.\n")
    source_file.write("File handling is important in Python.\n")
    source_file.write("This program copies file contents.")

    source_file.close()

    # Opening source file in read mode
    source_file = open("source.txt", "r")

    # Reading content
    content = source_file.read()

    source_file.close()

    # Opening destination file in write mode
    destination_file = open("destination.txt", "w")

    # Copying content
    destination_file.write(content)

    destination_file.close()

    # Counting total words
    total_words = len(content.split())

    # Displaying result
    print("File copied successfully.")

    print("Total Words Copied =", total_words)

# Handling file not found error
except FileNotFoundError:

    print("Error: Source file not found.")

# Handling other errors
except Exception as e:

    print("An error occurred:", e)

"""
Sample Output:

File copied successfully.
Total Words Copied = 15
"""