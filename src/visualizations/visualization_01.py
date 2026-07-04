# Sales by Category

import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

# Calculate Sales by Category
sales_by_category = (
    orders.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# Create Bar Chart
plt.figure(figsize=(8,5))

plt.bar(
    sales_by_category.index,
    sales_by_category.values
)

plt.title("Sales by Category")

plt.xlabel("Category")

plt.ylabel("Total Sales ($)")

plt.show()