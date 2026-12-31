"""Sales Data Dashboard (sample project).
Simple Python and Pandas analysis of sample sales data.
Run: pip install pandas, then python sales_data_dashboard.py
"""
import pandas as pd


data = {
    "product": ["A", "B", "A", "C", "B"],
    "region": ["North", "North", "South", "South", "East"],
    "quantity": [10, 5, 7, 3, 8],
    "price": [100, 200, 100, 300, 200],
}

df = pd.DataFrame(data)
df["revenue"] = df["quantity"] * df["price"]

print("Total revenue:", df["revenue"].sum())
print("Revenue by product:")
print(df.groupby("product")["revenue"].sum())
print("Revenue by region:")
print(df.groupby("region")["revenue"].sum())
