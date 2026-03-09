import pandas as pd
import numpy as np


# Load Dataset


df = pd.read_csv("ecommerce_sales.csv")

print("Dataset Preview")
print(df.head())

# convert date column
df["order_date"] = pd.to_datetime(df["order_date"])


# Feature Engineering


# revenue
df["revenue"] = df["quantity"] * df["price"]

# total cost
df["total_cost"] = df["quantity"] * df["cost"]

# profit
df["profit"] = df["revenue"] - df["total_cost"]

# month column
df["month"] = df["order_date"].dt.month

print("\nDataset After Feature Engineering")
print(df.head())


# Total Business Metrics


total_revenue = np.sum(df["revenue"])
total_profit = np.sum(df["profit"])
total_orders = df["order_id"].nunique()

print("\nTotal Revenue:", total_revenue)
print("Total Profit:", total_profit)
print("Total Orders:", total_orders)


# Region Sales Analysis


region_sales = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

print("\nSales by Region")
print(region_sales)


# Product Performance


product_sales = df.groupby("product")["revenue"].sum().sort_values(ascending=False)

print("\nTop Selling Products")
print(product_sales)


# Category Analysis


category_profit = df.groupby("category")["profit"].sum()

print("\nProfit by Category")
print(category_profit)


# Customer Analysis


top_customers = df.groupby("customer_name")["revenue"].sum().sort_values(ascending=False)

print("\nTop Customers")
print(top_customers.head())


# Monthly Revenue Trend


monthly_sales = df.groupby("month")["revenue"].sum()

print("\nMonthly Revenue")
print(monthly_sales)


# High Value Orders


high_value_orders = df[df["revenue"] > 1000]

print("\nHigh Value Orders")
print(high_value_orders)


# Export Results


df.to_csv("final_results.csv", index=False)

with pd.ExcelWriter("report.xlsx") as writer:

    df.to_excel(writer, sheet_name="Full Data")

    region_sales.to_excel(writer, sheet_name="Region Sales")

    product_sales.to_excel(writer, sheet_name="Product Sales")

    top_customers.to_excel(writer, sheet_name="Top Customers")

    monthly_sales.to_excel(writer, sheet_name="Monthly Sales")

print("\nReport Exported Successfully")