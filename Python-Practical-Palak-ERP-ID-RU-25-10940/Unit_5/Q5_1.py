# Name: Palak Kumari
# ERP ID : RU-25-10940
# Unit: 5
# Question Number: 5.1

import pandas as pd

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
                "Shoes", "Oil", "Headphones", "Jacket", "Sugar", "Camera", "Dress", "Tea"],
    "Units_Sold": [2, 5, 10, None, 4, 8, 3, 6, 12, 2, None, 9, 1, 5, 7],
    "Unit_Price": [15000, 800, 60, 55000, None, 50, 12000, 1500, 120, 2000, 2500, 45, 25000, 1800, 300]
}

df = pd.DataFrame(data)

# Add two intentional duplicate rows.
df = pd.concat([df, df.iloc[[1, 4]]], ignore_index=True)

print("Original data including duplicate rows:")
print(df)

df = df.drop_duplicates().copy()

# Fill numeric missing values with their column median.
for column in ["Units_Sold", "Unit_Price"]:
    df[column] = df[column].fillna(df[column].median())

# Fill any missing text values with the most frequent value (mode).
for column in ["Region", "Category", "Product"]:
    if df[column].isnull().any():
        df[column] = df[column].fillna(df[column].mode()[0])

# Series arithmetic: align the two Series by their index.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

print("\nCleaned data:")
print(df)
print("\nRows selected using loc (first 5 records):")
print(df.loc[df["Total_Sales"] > 1000, ["Order_ID", "Product", "Total_Sales"]].head())
print("\nRows selected using iloc (first 5 rows):")
print(df.iloc[:5, :])

print("\nGrouped summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescription:")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned data to cleaned_sales.csv")
