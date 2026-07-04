# Sales by Segment

import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Cleaned Dataset
# ==========================

file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

sales_by_segment = (
    orders.groupby("Segment")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))
plt.bar(sales_by_segment.index, sales_by_segment.values)
plt.title("Sales by Segment")
plt.xlabel("Segment")
plt.ylabel("Sales ($)")
plt.show()