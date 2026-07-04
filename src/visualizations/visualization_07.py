# Monthly Sales Trend

import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Cleaned Dataset
# ==========================

file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

monthly_sales = (
    orders.groupby(["Year", "Month"])["Sales"]
    .sum()
    .reset_index()
)

monthly_sales["Year-Month"] = (
    monthly_sales["Year"].astype(str)
    + "-"
    + monthly_sales["Month"].astype(str)
)

plt.figure(figsize=(14,5))
plt.plot(monthly_sales["Year-Month"], monthly_sales["Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.xticks(rotation=90)
plt.show()