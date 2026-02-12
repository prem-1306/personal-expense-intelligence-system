from datetime import datetime
from config import ALLOWED_CATEGORIES

def validate_date(date_str):
    try:
        datetime.strptime(date_str,"%Y-%m-%d")
        return True
    except ValueError:
        return False
    
def validate_amount(amount_str):
    try:
        amount = float(amount_str)
        if amount>0:
            return True
        return False
    except ValueError:
        return False
    
def validate_category(category):
    return category in ALLOWED_CATEGORIES    
