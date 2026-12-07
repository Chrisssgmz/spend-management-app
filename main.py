from datetime import date
from storage import load_expenses, save_expenses, FILE_NAME
from expenses import calculate_total_expenses, filter_expenses_by_category

def ask_for_amount(prompt):
    """Prompts the user for a valid float amount."""
    while True:
        entry = input(prompt).strip().replace(",", ".")
        try:
            amount = float(entry)
            if amount <= 0:
                print("\nError: the amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("\nError: please enter a valid number.")

def ask_for_non_empty_text(prompt):
    """Prompts the user for input until a non-empty string is provided."""
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("\nInput cannot be empty. Please try again.")

def register_expense(expenses):
    """Registers a new expense by prompting the user for details."""
    description = ask_for_non_empty_text("Enter a brief description of the expense: ")
    amount = ask_for_amount("Enter the expense amount: ")
    category = ask_for_non_empty_text("Enter the expense category: ")
    expense = {
        "description": description,
        "amount": amount,
        "category": category,
        "date": date.today().isoformat()
        }
    expenses.append(expense)
    print("\nExpense registered successfully.")
        
def show_table(expenses):
    """Displays all registered expenses in a tabular format."""
    if not expenses:
        print("\nNo expenses registered yet.")
        return

    print("\nRegistered Expenses:\n")
    print(f"{'#':<4} {'Amount':<10} {'Category':<20} {'Description':<30} {'Date':<10}")
    print("-" * 80)
    for i, expense in enumerate(expenses, start=1):
        print(f"{i:<4} {expense['amount']:<10.2f} {expense['category']:<20} {expense['description']:<30} {expense.get('date', 'N/A'):<10}")
    print("-" * 80)
    print(f"\nTotal: {calculate_total_expenses(expenses):<10.2f}")

def show_menu():
    """Prints the available options of the main menu."""
    print("\n" + "=" * 40)
    print("   PERSONAL EXPENSE MANAGER")
    print("=" * 40)
    print("1. Register an expense")
    print("2. View all expenses")
    print("3. Filter expenses by category")
    print("4. Delete an expense")
    print("5. Exit")
        
def delete_expense(expenses):
    if not expenses:
        print("\nNo expenses registered yet.")
        return
    else:
        show_table(expenses)
        entry = input("Enter the number of the expense to delete (or press Enter to cancel): ").strip()
        if not entry:
            return
        if not entry.isdigit():
            print("Error: the number must be an integer.")
            return
        index = int(entry) - 1
        if 0 <= index < len(expenses):
            deleted_expense = expenses.pop(index)
            save_expenses(expenses, FILE_NAME)
            print(f"\nExpense '{deleted_expense['description']}' deleted successfully.")
        else:
            print(f"\nNo expense found with number {entry}.")

def main():
    """Main function to run the expense management application."""

expenses = load_expenses(FILE_NAME)

while True:
    show_menu()
    option_selected = input("Select an option (1-5): ").strip()
    if option_selected == "1":
        register_expense(expenses)
        save_expenses(expenses, FILE_NAME)
    elif option_selected == "2":
        show_table(expenses)
    elif option_selected == "3":
        if not expenses:
            print("\nNo expenses registered yet.")
            continue
        else:
            category = ask_for_non_empty_text("Enter the category to filter by: ")
            filtered_expenses = filter_expenses_by_category(expenses, category)
            show_table(filtered_expenses)
    elif option_selected == "4":
        delete_expense(expenses)
    elif option_selected == "5":
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid option. Please select a valid option (1-5).")

if __name__ == "__main__":
    main()