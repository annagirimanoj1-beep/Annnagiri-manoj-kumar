"""Expense Tracker (sample project).
Track daily expenses in a CSV file that can be opened in Excel.
"""
import csv
import os
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


def add_expense(date, category, description, amount):
    exists = os.path.exists(FILE)
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not exists:
            writer.writeheader()
        writer.writerow({"date": date, "category": category, "description": description, "amount": amount})


def summary_by_category():
    totals = defaultdict(float)
    if not os.path.exists(FILE):
        print("No expenses yet.")
        return totals
    with open(FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            totals[row["category"]] += float(row["amount"])
    for category, total in totals.items():
        print(category, total)
    print("Total", sum(totals.values()))
    return totals


if __name__ == "__main__":
    add_expense("2027-01-01", "Food", "Sample lunch", 150)
    add_expense("2027-01-01", "Travel", "Sample bus fare", 50)
    summary_by_category()
