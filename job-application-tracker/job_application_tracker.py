"""Job Application Tracker (sample project).
Track company, role, status and interview dates in a CSV file
that can be opened in Excel.
"""
import csv
import os

FILE = "applications.csv"
FIELDS = ["company", "role", "status", "interview_date"]


def add_application(company, role, status="Applied", interview_date=""):
    exists = os.path.exists(FILE)
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not exists:
            writer.writeheader()
        writer.writerow({"company": company, "role": role, "status": status, "interview_date": interview_date})


def list_applications():
    if not os.path.exists(FILE):
        print("No applications yet.")
        return
    with open(FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            print(row)


if __name__ == "__main__":
    add_application("Example Company", "Data Analyst", "Applied", "2027-01-10")
    list_applications()
