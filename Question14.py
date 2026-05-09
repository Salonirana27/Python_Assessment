# Python Program to create a Line Chart
# using Matplotlib for Monthly Sales Data

# Importing matplotlib library
import matplotlib.pyplot as plt

# Monthly data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

sales = [12000, 15000, 18000, 17000, 21000, 25000,
         24000, 23000, 26000, 28000, 30000, 32000]

# Creating line chart
plt.plot(months, sales,
         color="blue",
         marker="o",
         linestyle="-",
         linewidth=2,
         label="Monthly Sales")

# Adding title
plt.title("Monthly Sales Data of Company")

# Adding labels
plt.xlabel("Months")
plt.ylabel("Sales Amount")

# Adding legend
plt.legend()

# Adding grid
plt.grid(True)

# Displaying chart
plt.show()

"""
Output:
A line chart will be displayed showing
monthly sales data with:
- Title
- X-axis label
- Y-axis label
- Legend
- Grid
"""