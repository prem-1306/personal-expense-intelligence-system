import csv
from collections import defaultdict
from config import DATA_FILE

def load_expenses():
    expenses=[]
    with open(DATA_FILE,mode="r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
        return expenses

def get_total_expenses(expenses):
    return sum(e["amount"] for e in expenses)      

def get_category_summary(expenses):
    summary=defaultdict(float)
    for e in expenses:
        summary[e["category"]]+=e["amount"]
    return dict(summary)

def get_monthly_summary(expenses):
    monthly=defaultdict(float)
    for e in expenses:
        month=e["date"][:7]
        monthly[month]+=e["amount"]
    return dict(monthly)

def get_highest_spend_category(category_summary):
    if not category_summary:
        return None,0
    category =max(category_summary,key=category_summary.get)
    return category,category_summary[category]