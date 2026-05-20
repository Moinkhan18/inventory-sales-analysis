import pandas as pd
import sqlite3
import os

# ── 1. Load Dataset ──────────────────────────────────────────────────────────
print("Loading dataset...")
df = pd.read_csv("Sample - Superstore.csv", encoding="latin-1")

# Standardize column names
df.columns = df.columns.str.strip().str.replace(" ", "_").str.replace("-", "_")
print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns\n")

# ── 2. Basic Cleaning ────────────────────────────────────────────────────────
print("Cleaning data...")
df.drop_duplicates(inplace=True)
df.dropna(subset=["Sales", "Quantity", "Profit"], inplace=True)
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Ship_Date"]  = pd.to_datetime(df["Ship_Date"])
df["Month"]      = df["Order_Date"].dt.to_period("M").astype(str)
df["Year"]       = df["Order_Date"].dt.year
print(f"After cleaning: {df.shape[0]} rows\n")

# ── 3. Sales Trend Analysis ──────────────────────────────────────────────────
print("=" * 55)
print("MONTHLY SALES TREND")
print("=" * 55)
monthly = df.groupby("Month")["Sales"].sum().reset_index()
monthly.columns = ["Month", "Total_Sales"]
monthly["Total_Sales"] = monthly["Total_Sales"].round(2)
print(monthly.tail(12).to_string(index=False))

# ── 4. Top Products by Sales ─────────────────────────────────────────────────
print("\n" + "=" * 55)
print("TOP 10 PRODUCTS BY SALES")
print("=" * 55)
top_products = (
    df.groupby("Product_Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
top_products["Sales"] = top_products["Sales"].round(2)
print(top_products.to_string(index=False))

# ── 5. Category Demand Analysis ──────────────────────────────────────────────
print("\n" + "=" * 55)
print("SALES & QUANTITY BY CATEGORY")
print("=" * 55)
category = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Avg_Profit=("Profit", "mean")
).reset_index()
category["Total_Sales"]  = category["Total_Sales"].round(2)
category["Avg_Profit"]   = category["Avg_Profit"].round(2)
print(category.to_string(index=False))

# ── 6. Sub-Category Level ────────────────────────────────────────────────────
print("\n" + "=" * 55)
print("TOP SUB-CATEGORIES BY QUANTITY SOLD")
print("=" * 55)
subcat = (
    df.groupby("Sub_Category")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
print(subcat.to_string(index=False))

# ── 7. Fast-Moving vs Slow-Moving ────────────────────────────────────────────
print("\n" + "=" * 55)
print("FAST-MOVING vs SLOW-MOVING ITEMS (by Quantity)")
print("=" * 55)
product_qty = df.groupby("Product_Name")["Quantity"].sum().reset_index()
threshold   = product_qty["Quantity"].median()
product_qty["Stock_Status"] = product_qty["Quantity"].apply(
    lambda x: "Fast-Moving" if x > threshold else "Slow-Moving"
)
fast = product_qty[product_qty["Stock_Status"] == "Fast-Moving"].shape[0]
slow = product_qty[product_qty["Stock_Status"] == "Slow-Moving"].shape[0]
print(f"Fast-Moving Products : {fast}")
print(f"Slow-Moving Products : {slow}")
print(f"Threshold (median qty): {threshold}")

# ── 8. SQL Analysis ──────────────────────────────────────────────────────────
print("\n" + "=" * 55)
print("SQL ANALYSIS")
print("=" * 55)

conn = sqlite3.connect(":memory:")
df.to_sql("sales", conn, index=False, if_exists="replace")

queries = {
    "Total Sales Per Category": """
        SELECT Category, ROUND(SUM(Sales), 2) AS Total_Sales
        FROM sales
        GROUP BY Category
        ORDER BY Total_Sales DESC
    """,
    "Monthly Sales Aggregation (Last 6 Months)": """
        SELECT Month, ROUND(SUM(Sales), 2) AS Monthly_Sales
        FROM sales
        GROUP BY Month
        ORDER BY Month DESC
        LIMIT 6
    """,
    "Top 5 Most Profitable Products": """
        SELECT Product_Name, ROUND(SUM(Profit), 2) AS Total_Profit
        FROM sales
        GROUP BY Product_Name
        ORDER BY Total_Profit DESC
        LIMIT 5
    """,
    "Bottom 5 Loss-Making Products": """
        SELECT Product_Name, ROUND(SUM(Profit), 2) AS Total_Profit
        FROM sales
        GROUP BY Product_Name
        ORDER BY Total_Profit ASC
        LIMIT 5
    """,
    "Inventory Tracking - Low Quantity Sub-Categories": """
        SELECT Sub_Category, SUM(Quantity) AS Total_Qty
        FROM sales
        GROUP BY Sub_Category
        ORDER BY Total_Qty ASC
        LIMIT 5
    """
}

for title, query in queries.items():
    print(f"\n--- {title} ---")
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

conn.close()

# ── 9. Export Summary ────────────────────────────────────────────────────────
os.makedirs("output", exist_ok=True)
monthly.to_csv("output/monthly_sales_trend.csv", index=False)
top_products.to_csv("output/top_products.csv", index=False)
category.to_csv("output/category_analysis.csv", index=False)
product_qty.to_csv("output/fast_slow_moving.csv", index=False)

print("\n" + "=" * 55)
print("Exported CSVs to /output folder")
print("Analysis Complete!")
print("=" * 55)
