# Yearly Sales Trend

import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Cleaned Dataset
# ==========================

file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

yearly_sales = (
    orders.groupby("Year")["Sales"]
    .sum()
)

plt.figure(figsize=(7,5))
plt.plot(
    yearly_sales.index.astype(str),
    yearly_sales.values,
    marker="o"
)

plt.title("Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Sales ($)")
plt.show()
