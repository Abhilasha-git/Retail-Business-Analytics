# Top 10 Products

import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Cleaned Dataset
# ==========================

file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

top_products = (
    orders.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12,6))
plt.barh(top_products.index, top_products.values)
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales ($)")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.show()
