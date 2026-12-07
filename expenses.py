def filter_expenses_by_category(expenses, category):
    """Filters the list of expenses by a given category."""
    filtred = []
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            filtred.append(expense)
    return filtred

def calculate_total_expenses(expenses):
    """Calculates the total amount of all registered expenses."""
    return sum(expense["amount"] for expense in expenses)