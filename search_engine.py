from datetime import datetime

def filter_by_category(expenses,category):
    """
    Returns expenses matching a specific category
    """

    result=[]
    for e in expenses:
        if e["category"]==category:
            result.append(e)
    return result

def filter_by_date_range(expenses,start_date,end_date):
    """
    Returns expenses between start_date and end_date (inclusive)
    Dates expected in YYYY-MM-DD format
    """

    result=[]
    start=datetime.strptime(start_date,"%Y-%m-%d")
    end=datetime.strptime(end_date,"%Y-%m-%d")

    for e in expenses:
        expense_date=datetime.strptime(e["date"],"%Y-%m-%d")
        if start<=expense_date<=end:
            result.append(e)
    return result

def filter_by_min_amount(expenses,min_amount):
    """
    Returns expenses where amount >= min_amount
    """
    result=[]

    for e in expenses:
        if e["amount"]>=min_amount:
            result.append(e)
    return result        

    