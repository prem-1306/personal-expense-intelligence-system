import csv
from config import DATA_FILE,CATEGORY_LIMITS,MAX_SINGLE_EXPENSE

def check_single_expense(amount):
    if amount>MAX_SINGLE_EXPENSE:
        return f"⚠️ High single expense detected ! : ₹ {amount}"
    return None

def get_month_key(date):
    return date[:7] # we get this format YYYY-MM

def check_monthly_category_limit(date,category,amount):
    month=get_month_key(date)
    total=0

    try:
        with open(DATA_FILE,mode="r") as file:
            reader=csv.DictReader(file)
            for row in reader:
                if row["category"]==category and row["date"].startswith(month):
                    total+=float(row["amount"])
    except FileNotFoundError:
        pass

    limit = CATEGORY_LIMITS.get(category)

    if limit and (total+amount)>limit:
        return f"⚠️ Monthly {category} limit crossed for {month} by {(total+amount)-limit}"
    return None




