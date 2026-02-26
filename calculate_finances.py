from constants import *
from variable_saves import save_variable, load_variable

def calculate_finances(current_check, stored_totals):
    #Income
    after_bills = current_check - total_bills
    bills_results = {}

    #Bills
    for bill, old_total in stored_totals.items():
        amount = current_payments[bill]
        limit = limits[bill]
        bills_results[bill] = update_totals(old_total, amount, limit)

    #Remaining after Bills
    after_bills = round(after_bills, 2)

    #Remaining after Investing
    remaining_after_investing = round(after_bills - roth_ira - hsa, 2)

    #Remaining Allocation
    if remaining_after_investing > 0:
        guilt_free_spending = remaining_after_investing * guilt_free_percent
        total_savings = remaining_after_investing * savings_percent
        house_savings = total_savings * house_savings_percent
        travel_savings = total_savings * travel_savings_percent
        random_investing = total_savings * random_investing_percent
        tattoo_savings = total_savings * tattoo_savings_percent
        future_wedding_savings = total_savings * future_wedding_savings_percent

        tattoo_savings_total = load_variable("tattoo_savings_total")
        tattoo_savings_total = update_totals(tattoo_savings_total, tattoo_savings)
        save_variable("tattoo_savings_total", tattoo_savings_total)

        future_wedding_savings_total = load_variable("future_wedding_savings_total")
        future_wedding_savings_total = update_totals(future_wedding_savings_total, future_wedding_savings)
        save_variable("future_wedding_savings_total", future_wedding_savings_total)
    return {
        "summary": {
            "after_bills": round(after_bills, 2),
            "remaining": remaining_after_investing,
        },
        "bills": bills_results,
        "allocation": {
            "guilt_free": guilt_free_spending,

            "total_savings": total_savings,

            "house_savings_added": house_savings,
            "travel_savings_added": travel_savings,
            "random_investing_added": random_investing,

            "tattoo_savings_added": tattoo_savings,
            "tattoo_savings_total": tattoo_savings_total,
            
            "wedding_savings_added": future_wedding_savings,
            "wedding_savings_total": future_wedding_savings_total,
        }
    }

def update_totals(total, amount, limit=None):
    if limit is not None and total >= limit:
        total = 0
    return total + amount

def apply_updates(results):
    """
    Save all numeric totals from a results dictionary.
    Nested dictionaries are handled recursively.
    Non-numeric values are ignored.
    """
    def save_nested(d):
        for key, value in d.items():
            if isinstance(value, dict):
                # Recurse into nested dictionary
                save_nested(value)
            elif isinstance(value, (int, float)):
                # Save numeric values only
                save_variable(f"{key}_total", value)
            else:
                # Ignore non-numeric values
                continue

    save_nested(results)