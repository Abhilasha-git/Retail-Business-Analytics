# Top 10 Products

import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Cleaned Dataset
# ==========================

file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

loss_products = (
    orders.groupby("Product Name")["Profit"]
    .sum()
    .sort_values()
    .head(10)
)

plt.figure(figsize=(12,6))
plt.barh(loss_products.index, loss_products.values)
plt.title("Top 10 Loss-Making Products")
plt.xlabel("Profit ($)")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.show()