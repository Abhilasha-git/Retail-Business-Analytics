import pandas as pd

file_path = "../data/raw/Sample - Superstore.xls"

orders = pd.read_excel(file_path, sheet_name="Orders")

print("Dataset Shape:", orders.shape)
print("\nFirst 5 Rows:")
print(orders.head())


print("\nColumns:")
print(orders.columns)

print("\nDataset Info:")
print(orders.info())

print("\nMissing Values:")
print(orders.isnull().sum())

print("\nDuplicate Rows:")
print(orders.duplicated().sum())