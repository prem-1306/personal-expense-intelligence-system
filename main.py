import os 
import csv
from config import DATA_FILE,ALLOWED_CATEGORIES
from validation import validate_amount,validate_category,validate_date
from rules_engine import check_monthly_category_limit,check_single_expense
from analytics import ( 
    load_expenses,
    get_category_summary,
    get_highest_spend_category,
    get_monthly_summary,
    get_total_expenses
)

from search_engine import filter_by_category,filter_by_date_range,filter_by_min_amount


def initialize_csv():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE,mode="w",newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["date","category","amount","description"])

def add_expenses():
    print("\n=== Add Expenses ===")

    date = input("Enter date (YYYY-MM-DD): ")
    if not validate_date(date):
        print("❌ Invalid date format.")
        return
    
    category = input (f"Enter Category {ALLOWED_CATEGORIES}: ")
    if not validate_category(category):
        print("❌ Invalid Category. ")
        return
    
    amount_str = input ("Enter amount : ₹")
    if not validate_amount(amount_str):
        print("❌ Invalid amount. ")
        return
    amount=float(amount_str)
     
    description = input("Enter description: ")

    warnings=[]

    single_warning = check_single_expense(amount)
    if single_warning:
        warnings.append(single_warning)
    
    monthly_warning = check_monthly_category_limit(date,category,amount)
    if monthly_warning:
        warnings.append(monthly_warning)

    
    for w in warnings:
        print(w)

    

    with open(DATA_FILE,mode="a", newline="")as file:
        writer=csv.writer(file)            
        writer.writerow([date,category,amount,description])

    print(" ✅ Expenses save successfully.")


def view_insights():
    expenses = load_expenses()

    if not expenses :
        print("No expense data found.")
        return
    
    total = get_total_expenses(expenses)
    category_summary=get_category_summary(expenses)
    monthly_summary=get_monthly_summary(expenses)
    top_category,top_amount=get_highest_spend_category(category_summary)

    print("\n=== Expense Insights ===\n")
    print(f"\n Total Expenses: ₹ {total}")

    print("\nCategory-wise Breakdown:")
    for category,amount in category_summary.items():
        print(f"{category}: ₹ {amount}")

    print("\nMonthly Summary:")  
    for month,amount in monthly_summary.items():
        print(f"{month}: ₹ {amount}")

    if top_category:
        print(
            f"\nHighest Spend Category: {top_category} (₹ {top_amount})"
        )


def print_expenses(expenses):
    if not expenses:
        print("\nNO expense found.")
        return
    
    print("\nDate       Category        Amount      Description")
    print("-"*50)

    for e in expenses:
        print(
            f"{e['date']:12} "
            f"{e['category']:12} "
            f"{e['amount']:8} "
            f"{e['description']}"
        )

def search_expenses():
    expenses=load_expenses()


    if not expenses:
        print("No expense data available.")
        return
    
    print("\n--- Search / Filter Expenses ---")
    print("1. Filter by Category")
    print("2. Filter by Date Range")
    print("3. Filter by Minimum Amount")

    choice=input("\nChoose filter option (1-3): ")

    if choice=="1":
        category=input(f"Enter category {ALLOWED_CATEGORIES}: ")
        filtered=filter_by_category(expenses,category)
        print_expenses(filtered)
    
    elif choice=="2":
        start_date=input("\nEnter start date (YYYY-MM-DD): ")
        end_date=input("Enter end date (YYYY_MM_DD): ")
        filtered=filter_by_date_range(expenses,start_date,end_date)
        print_expenses(filtered)

    elif choice=="3":
        min_amount=float(input("\nEnter minimum amount : ₹ "))
        filtered=filter_by_min_amount(expenses,min_amount)
        print_expenses(filtered)

    else:
        print(" ⚠️ Invalid Filter Option ")
    return

def show_menu():
    print("\n === Personal Expense Intelligence System ===")
    print("1. Add Expenses")
    print("2. View Insights")
    print("3. Search / Filter Expenses")
    print("4. Exit")

def main():
    initialize_csv()
    print("System starting.....")
    while True:
        show_menu()
        choice = input("ENTER YOUR CHOICE (1-4): ")


        if choice=="1":
            add_expenses()
        elif choice=="2":
            view_insights()
        elif choice=="3":
            search_expenses()
        elif choice=="4":
            print("Exiting Sytem, Goodbye !")
            break
        else:
            print("⚠️ Invalid Choice. Please enter 1-4")

if __name__=="__main__":
    main()
