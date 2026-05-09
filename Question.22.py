# Python Program to read sales data from CSV file
# using Pandas and plot a bar chart
# representing product-wise sales using Matplotlib

# Importing libraries
import pandas as pd
import matplotlib.pyplot as plt

# Creating sample sales data
data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Printer", "Monitor"],
    "Sales": [50000, 35000, 20000, 15000, 25000]
}

# Creating DataFrame
sales_df = pd.DataFrame(data)

# Saving DataFrame into CSV file
sales_df.to_csv("sales_data.csv", index=False)

# Reading CSV file
df = pd.read_csv("sales_data.csv")

# Displaying sales data
print("Sales Data:\n")
print(df)

# Creating bar chart
plt.bar(df["Product"], df["Sales"], color="skyblue")

# Adding title
plt.title("Product-wise Sales")

# Adding labels
plt.xlabel("Products")
plt.ylabel("Sales Amount")

# Adding grid
plt.grid(axis="y")

# Displaying chart
plt.show()

"""
Sample Output:

Sales Data:

   Product  Sales
0   Laptop  50000
1   Mobile  35000
2   Tablet  20000
3   Printer 15000
4   Monitor 25000

A bar chart will be displayed showing
product-wise sales.
"""