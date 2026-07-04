import pandas as pd

file_path = "../data/processed/orders_clean.csv"

orders = pd.read_csv(file_path)

print("Shape:", orders.shape)

print("\nFirst 5 Rows:")
print(orders.head())

# KPI 1
total_sales = orders["Sales"].sum()

print(f"Total Sales : ${total_sales:,.2f}")

#KPI 2
total_profit = orders["Profit"].sum()

print(f"Total Profit: ${total_profit:,.2f}")

# KPI 3
total_order_records = orders["Order ID"].count()
print(f"Total Order Records: {total_order_records}")

# KPI 4
total_unique_orders = orders["Order ID"].nunique()
print(f"Total Unique Orders: {total_unique_orders}")

# KPI 5
average_sales = orders["Sales"].mean()
print(f"Average Sales per Order Record: ${average_sales:,.2f}")

# Sales by Category (Updated)
sales_by_category = (
    orders.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Category:")
print(sales_by_category)

profit_by_category = (
    orders.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nProfit by Category:")
print(profit_by_category)

profit_margin = (total_profit / total_sales) * 100
print(f"Overall Profit Margin: {profit_margin:.2f}%")

sales_by_region = (
    orders.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Region:")
print(sales_by_region)

profit_by_region = (
    orders.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nProfit by Region:")
print(profit_by_region)

# -------------------------------
# Profit Margin by Region
# -------------------------------

profit_margin_by_region = (
    (profit_by_region / sales_by_region) * 100
).sort_values(ascending=False)

print("\nProfit Margin by Region (%):")
print(profit_margin_by_region.round(2))

# -------------------------------
# Sales by Segment
# -------------------------------

sales_by_segment = (
    orders.groupby("Segment")["Sales"]
    .sum()
    .sort_values(ascending=False)
    )

print("\nSales by Segment:")
print(sales_by_segment)

# -------------------------------
# Profit by Segment
# -------------------------------

profit_by_segment = (
    orders.groupby("Segment")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nProfit by Segment:")
print(profit_by_segment)

# -------------------------------
# Top 10 Customers by Sales
# -------------------------------

top_customers = (
    orders.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Customers by Sales:")
print(top_customers)

# -------------------------------
# Top 10 Products by Sales
# -------------------------------
top_products = (
    orders.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Sales:")
print(top_products)

# -------------------------------
# Top 10 Loss-Making Products
# -------------------------------
loss_products = (
    orders.groupby("Product Name")["Profit"]
    .sum()
    .sort_values()
    .head(10)
)

print("\nTop 10 Loss-Making Products:")
print(loss_products)

# -------------------------------
# Monthly Sales Trend
# -------------------------------

monthly_sales = (
    orders.groupby(["Year", "Month Name"])["Sales"]
    .sum()
)
print("\nMonthly Sales Trend:")
print(monthly_sales)

# -------------------------------
# Yearly Sales Trend
# -------------------------------

yearly_sales = (
    orders.groupby("Year")["Sales"]
    .sum()
)

print("\nYearly Sales Trend:")
print(yearly_sales)