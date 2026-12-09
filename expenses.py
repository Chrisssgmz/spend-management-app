from typing import Any


def filter_expenses_by_category(
    expenses: list[dict[str, Any]], category: str
) -> list[dict[str, Any]]:
    """Filters the list of expenses by a given category."""
    return [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]


def calculate_total_expenses(expenses: list[dict[str, Any]]) -> float:
    """Calculates the total amount of all registered expenses."""
    return sum(expense["amount"] for expense in expenses)