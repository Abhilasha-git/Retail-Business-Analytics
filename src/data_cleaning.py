import pandas as pd

file_path = "../data/raw/Sample - Superstore.xls"

orders = pd.read_excel(
    file_path,
    sheet_name="Orders"
)

orders["Year"] = orders["Order Date"].dt.year
orders["Month"] = orders["Order Date"].dt.month
orders["Month Name"] = orders["Order Date"].dt.month_name()
orders["Quarter"] = orders["Order Date"].dt.quarter

orders["Shipping Days"] = (orders["Ship Date"] - orders["Order Date"]).dt.days
print(orders[["Order Date", "Year"]].head())
print(orders[["Order Date", "Year", "Month", "Month Name"]].head())
print(orders[["Order Date", "Year", "Month", "Month Name", "Quarter"]].head())
print(
    orders[
        [
            "Order Date",
            "Ship Date",
            "Shipping Days"
        ]
    ].head()
)

output_path = "../data/processed/orders_clean.csv"

orders.to_csv(output_path, index=False)

print("✅ Cleaned dataset saved successfully!")