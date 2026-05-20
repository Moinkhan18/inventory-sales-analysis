# Inventory & Sales Analysis Dashboard

A data analysis project built using Python, Pandas, and SQL to explore retail sales and inventory patterns from a real-world dataset.

## Project Overview

This project analyzes retail transaction data to uncover sales trends, identify fast-moving and slow-moving products, and generate inventory insights using structured queries.

## Tech Stack

- **Python** – core scripting and data processing
- **Pandas** – data cleaning, transformation, and analysis
- **SQLite (via sqlite3)** – SQL queries for aggregation and trend analysis
- **CSV** – output reports

## Dataset

Uses the [Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) from Kaggle.

- 9,994 transaction records
- 50+ unique products across 3 categories and 17 sub-categories
- Covers order date, sales, quantity, profit, product name, region

## What This Project Does

1. **Data Cleaning** – removes duplicates, handles nulls, parses dates
2. **Monthly Sales Trend** – aggregates sales by month to identify seasonal patterns
3. **Top Products Analysis** – identifies top 10 products by revenue
4. **Category & Sub-category Demand** – breaks down sales and quantity by category
5. **Fast-Moving vs Slow-Moving** – classifies products above/below median quantity sold
6. **SQL Queries** – runs structured queries for:
   - Sales aggregation by category
   - Monthly trend (last 6 months)
   - Top 5 profitable products
   - Bottom 5 loss-making products
   - Low-stock sub-categories
7. **CSV Exports** – saves summary tables to `/output` folder

## How to Run

### 1. Install dependencies
```bash
pip install pandas
```

### 2. Download the dataset
Download `Sample - Superstore.csv` from [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)  
Rename it to `superstore.csv` and place it in the project folder.

### 3. Run the script
```bash
python analysis.py
```

### 4. Check outputs
Results are printed to the terminal and exported to the `/output` folder.

## Output Files

| File | Description |
|------|-------------|
| `monthly_sales_trend.csv` | Month-wise total sales |
| `top_products.csv` | Top 10 products by revenue |
| `category_analysis.csv` | Sales, quantity, profit by category |
| `fast_slow_moving.csv` | Product classification by movement |

## Key Insights (Sample)

- Technology category consistently drives the highest revenue
- Furniture has high sales but lower profit margins
- Binders and Paper are the fastest-moving sub-categories by quantity
- Some products in Tables sub-category show consistent losses

## Project Structure

```
inventory-sales-analysis/
│
├── analysis.py          # Main analysis script
├── superstore.csv       # Dataset (download from Kaggle)
├── README.md            # Project documentation
└── output/
    ├── monthly_sales_trend.csv
    ├── top_products.csv
    ├── category_analysis.csv
    └── fast_slow_moving.csv
```
