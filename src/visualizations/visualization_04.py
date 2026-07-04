# Profit by Region

import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Cleaned Dataset
# ==========================

file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

# PROFIT BY REGION 

profit_by_region = (
    orders.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))
plt.bar(profit_by_region.index, profit_by_region.values)
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit ($)")
plt.show()