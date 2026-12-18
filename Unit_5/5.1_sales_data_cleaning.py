# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import pandas as pd

data = {
    "Order_ID": list(range(1, 16)),
    "Date": ["2026-12-01"] * 15,
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Food", "Tech", "Food", "Clothing", "Tech", "Food", "Clothing", "Tech",
                 "Food", "Clothing", "Tech", "Food", "Clothing", "Tech", "Food"],
    "Product": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O"],
    "Units_Sold": [2, 1, None, 4, 3, 2, 5, 1, 3, None, 2, 4, 1, 2, 3],
    "Unit_Price": [100, 500, 150, 200, None, 120, 80, 700, 90, 250, 400, 130, 220, 600, 110]
}

df = pd.DataFrame(data)

# Add two duplicate transactions as required.
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)
print("Original rows including duplicates:", len(df))

# Remove duplicate rows.
df = df.drop_duplicates()

# Fill numeric missing values with median.
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Fill categorical missing values with mode.
df.loc[2, "Region"] = None
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

# Series arithmetic and index alignment.
units_series = df["Units_Sold"]
price_series = df["Unit_Price"]
df["Total_Sales"] = units_series * price_series

print("\nCleaned DataFrame:\n", df)
print("\nFiltered using loc:\n", df.loc[df["Total_Sales"] > 500, ["Order_ID", "Product", "Total_Sales"]])
print("\nSelected using iloc:\n", df.iloc[0:5, 0:4])

print("\nRegion-wise summary:\n",
      df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory-wise summary:\n",
      df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescriptive statistics:\n", df.describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
