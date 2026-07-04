# Sales by Region

import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

sales_by_region = (
    orders.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))
plt.bar(sales_by_region.index, sales_by_region.values)
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales ($)")
plt.show()