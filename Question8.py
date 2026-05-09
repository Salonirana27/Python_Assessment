# Python Program to perform set operations:
# Union, Intersection, Symmetric Difference, and Subset

# Taking input for first set
set1 = set(map(int, input("Enter elements of Set 1 separated by space: ").split()))

# Taking input for second set
set2 = set(map(int, input("Enter elements of Set 2 separated by space: ").split()))

# Performing Union
union_result = set1.union(set2)

# Performing Intersection
intersection_result = set1.intersection(set2)

# Performing Symmetric Difference
symmetric_difference_result = set1.symmetric_difference(set2)

# Displaying results
print("\nUnion of Set 1 and Set 2:")
print(union_result)

print("\nIntersection of Set 1 and Set 2:")
print(intersection_result)

print("\nSymmetric Difference of Set 1 and Set 2:")
print(symmetric_difference_result)

# Checking subset
if set1.issubset(set2):
    print("\nSet 1 is a subset of Set 2")

elif set2.issubset(set1):
    print("\nSet 2 is a subset of Set 1")

else:
    print("\nNeither set is a subset of the other")

"""
Sample Input:
Enter elements of Set 1 separated by space:
1 2 3 4 5

Enter elements of Set 2 separated by space:
4 5 6 7 8

Sample Output:

Union of Set 1 and Set 2:
{1, 2, 3, 4, 5, 6, 7, 8}

Intersection of Set 1 and Set 2:
{4, 5}

Symmetric Difference of Set 1 and Set 2:
{1, 2, 3, 6, 7, 8}

Neither set is a subset of the other
"""