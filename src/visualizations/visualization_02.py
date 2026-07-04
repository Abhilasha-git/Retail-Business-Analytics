# Profit by category

import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

# Calculate Profit by Category
profit_by_category = (
    orders.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

# Create chart
plt.figure(figsize=(8,5))

plt.bar(
    profit_by_category.index,
    profit_by_category.values
)

plt.title("Profit by Category")

plt.xlabel("Category")

plt.ylabel("Profit ($)")

plt.show()