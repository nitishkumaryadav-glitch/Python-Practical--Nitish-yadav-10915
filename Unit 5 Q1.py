import pandas as pd

data = {
    "Order_ID": range(1, 16),
    "Date": ["2026-12-01"] * 15,
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Category": [
        "A", "B", "A", "C", "B",
        "A", "C", "B", "A", "C",
        "B", "A", "C", "B", "A"
    ],
    "Product": [
        "Pen", "Book", "Bag", "Pen", "Book",
        "Bag", "Pen", "Book", "Bag", "Pen",
        "Book", "Bag", "Pen", "Book", "Bag"
    ],
    "Units_Sold": [
        10, 20, 15, 12, 25,
        18, 14, 22, 16, 11,
        30, 13, 17, 19, 21
    ],
    "Unit_Price": [
        10, 20, 30, 10, 20,
        30, 10, 20, 30, 10,
        20, 30, 10, 20, 30
    ]
}

df = pd.DataFrame(data)

# Add missing values and duplicate row
df.loc[2, "Units_Sold"] = None
df.loc[5, "Unit_Price"] = None

df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Data:")
print(df)

print("\nMean:", df["Total_Sales"].mean())
print("Total Sales:", df["Total_Sales"].sum())
print("Maximum:", df["Total_Sales"].max())

# Group by Region
print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Group by Category
print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned file saved!")