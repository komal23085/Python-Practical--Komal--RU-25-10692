# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

from pathlib import Path
import pandas as pd
import numpy as np

folder = Path(__file__).resolve().parent
csv_file = folder / "sales_data.csv"

# Create 15 sales transactions with missing values and duplicate rows.
data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-05",
             "2026-12-06", "2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10",
             "2026-12-11", "2026-12-12", "2026-12-13", "2026-12-14", "2026-12-15"],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing", "Food"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Wheat", "Tablet",
                "Jacket", "Oil", "Headphones", "Shoes", "Tea", "Camera", "Dress", "Milk"],
    "Units_Sold": [2, 3, 5, 1, np.nan, 4, 2, 3, 6, 2, 1, 5, 2, 3, 4],
    "Unit_Price": [15000, 800, 100, 55000, 1200, 60, np.nan, 2500, 140, 2000,
                   1800, 300, 25000, 1600, 55]
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[0, 4]]], ignore_index=True)  # add 2 duplicate rows
df.to_csv(csv_file, index=False)

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
print("\nMissing values before cleaning:")
print(df.isnull().sum())

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# Series arithmetic: align the two Series by their common DataFrame index.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units.mul(price)

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nRows selected using loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])

print("\nFirst five rows selected using iloc:")
print(df.iloc[:5, :])

print("\n--- GROUP SUMMARY BY REGION ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- GROUP SUMMARY BY CATEGORY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- DESCRIPTIVE STATISTICS ---")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

clean_file = folder / "sales_data_cleaned.csv"
df.to_csv(clean_file, index=False)
print("\nSaved:", csv_file.name, "and", clean_file.name)
