# Python Program to generate random temperature data
# using NumPy and plot histogram using Matplotlib

# Importing libraries
import numpy as np
import matplotlib.pyplot as plt

# Generating random temperature data
# 100 temperature values between 20 and 45
temperature_data = np.random.randint(20, 46, 100)

# Displaying temperature data
print("Random Temperature Data:\n")
print(temperature_data)

# Creating histogram
plt.hist(temperature_data,
         bins=10,
         color="orange",
         edgecolor="black")

# Adding title
plt.title("Temperature Distribution Histogram")

# Adding labels
plt.xlabel("Temperature")
plt.ylabel("Frequency")

# Adding grid
plt.grid(True)

# Displaying histogram
plt.show()

"""
Output:
A histogram will be displayed showing
temperature distribution.
"""