# Profit by Segment

import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Cleaned Dataset
# ==========================

file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

profit_by_segment = (
    orders.groupby("Segment")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))
plt.bar(profit_by_segment.index, profit_by_segment.values)
plt.title("Profit by Segment")
plt.xlabel("Segment")
plt.ylabel("Profit ($)")
plt.show()