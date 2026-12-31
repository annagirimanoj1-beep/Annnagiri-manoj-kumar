"""Customer Churn Analysis (sample data analyst project).
Uses Python and Pandas to analyse sample customer churn data:
overall churn rate and churn rate by segment (plan and region).
Run: pip install pandas, then python customer_churn_analysis.py
"""
import pandas as pd


data = {
    "customer_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "plan": ["Basic", "Basic", "Premium", "Premium", "Basic", "Premium", "Basic", "Premium", "Basic", "Premium"],
    "region": ["North", "South", "North", "East", "South", "North", "East", "South", "North", "East"],
    "tenure_months": [2, 12, 24, 3, 5, 18, 1, 9, 7, 30],
    "monthly_charge": [299, 299, 799, 799, 299, 799, 299, 799, 299, 799],
    "churned": [1, 0, 0, 1, 1, 0, 1, 0, 0, 0],
}

df = pd.DataFrame(data)

print("Sample customers:", len(df))
print("Overall churn rate (%):", round(df["churned"].mean() * 100, 2))

print("\nChurn rate by plan (%):")
print((df.groupby("plan")["churned"].mean() * 100).round(2))

print("\nChurn rate by region (%):")
print((df.groupby("region")["churned"].mean() * 100).round(2))

print("\nAverage tenure (months) churned vs retained:")
print(df.groupby("churned")["tenure_months"].mean().round(2))

print("\nMonthly revenue at risk from churned customers:")
print(df.loc[df["churned"] == 1, "monthly_charge"].sum())
