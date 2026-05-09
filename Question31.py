# Python Program to plot a pie chart showing
# market share of smartphone brands
# and highlight the brand with maximum market share

import matplotlib.pyplot as plt

# Smartphone brands and market share
brands = ["Samsung", "Apple", "Xiaomi", "Vivo", "Oppo"]
market_share = [28, 25, 20, 15, 12]

# Finding maximum market share
max_share = max(market_share)
max_index = market_share.index(max_share)

# Explode list to highlight maximum market share brand
explode = []

for i in range(len(market_share)):

    if i == max_index:
        explode.append(0.1)
    else:
        explode.append(0)

# Creating pie chart
plt.pie(market_share,
        labels=brands,
        autopct="%1.1f%%",
        explode=explode,
        startangle=90)

# Adding title
plt.title("Smartphone Brand Market Share")

# Adding legend
plt.legend()

# Displaying chart
plt.show()

"""
Output:
A pie chart will be displayed.
The brand with maximum market share will be highlighted.
"""