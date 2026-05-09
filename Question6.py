# Python Program to merge two lists,
# remove duplicates, sort in descending order,
# and display numbers divisible by both 3 and 5

# Taking input for first list
list1 = list(map(int, input("Enter elements of first list separated by space: ").split()))

# Taking input for second list
list2 = list(map(int, input("Enter elements of second list separated by space: ").split()))

# Merging lists
merged_list = list1 + list2

# Removing duplicates
unique_list = list(set(merged_list))

# Sorting in descending order
unique_list.sort(reverse=True)

# Displaying final sorted list
print("\nFinal List after removing duplicates and sorting:")
print(unique_list)

# Finding numbers divisible by both 3 and 5
print("\nNumbers divisible by both 3 and 5:\n")

for num in unique_list:

    if num % 3 == 0 and num % 5 == 0:
        print(num, end=" ")

"""
Sample Input:
Enter elements of first list separated by space:
10 15 20 30 45

Enter elements of second list separated by space:
45 60 75 10 90

Sample Output:

Final List after removing duplicates and sorting:
[90, 75, 60, 45, 30, 20, 15, 10]

Numbers divisible by both 3 and 5:

90 75 60 45 30 15
"""