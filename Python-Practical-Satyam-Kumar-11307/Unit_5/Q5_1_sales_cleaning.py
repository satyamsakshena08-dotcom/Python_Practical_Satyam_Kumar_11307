# Name: Satyam Kumar | Roll No: ERP-11307 | Unit: 5 | Question: 5.1
import pandas as pd

data = [
    [1001, "2026-01-01", "North", "Food", "Rice", 5, 50],
    [1002, "2026-01-02", "South", "Clothes", "Shirt", 3, 400],
    [1003, "2026-01-03", "East", "Food", "Oil", 4, 120],
    [1004, "2026-01-04", "West", "Electronics", "Mouse", 2, 500],
    [1005, "2026-01-05", "North", "Food", "Wheat", None, 45],
    [1006, "2026-01-06", "South", "Clothes", "Jeans", 2, None],
    [1007, "2026-01-07", "East", "Electronics", "Keyboard", 1, 900],
    [1008, "2026-01-08", "West", "Food", "Sugar", 6, 40],
    [1009, "2026-01-09", "North", "Clothes", "T-Shirt", 4, 250],
    [1010, "2026-01-10", "South", "Food", "Tea", 3, 180],
    [1011, "2026-01-11", "East", "Clothes", "Jacket", 1, 1200],
    [1012, "2026-01-12", "West", "Electronics", "USB", 5, 150],
    [1013, "2026-01-13", "North", "Electronics", "Speaker", 2, 700],
    [1014, "2026-01-14", "South", "Food", "Flour", 7, 35],
    [1015, "2026-01-15", "East", "Food", "Salt", 8, 20],
    [1001, "2026-01-01", "North", "Food", "Rice", 5, 50],
    [1002, "2026-01-02", "South", "Clothes", "Shirt", 3, 400]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

print("--- ORIGINAL DATA ---")
print(df)
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n--- CLEANED DATA ---")
print(df)
print("\nUsing loc:")
print(df.loc[df["Total_Sales"] > 500, ["Order_ID", "Product", "Total_Sales"]])
print("\nUsing iloc:")
print(df.iloc[:5])
print("\nRegion summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescription:")
print(df.describe())
df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
