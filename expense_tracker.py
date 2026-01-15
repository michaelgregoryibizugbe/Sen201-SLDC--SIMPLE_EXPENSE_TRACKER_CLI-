# Simple Expense Tracker Implementation

# Global list to store expense data
expenses = []

def add_expense(item_name, amount):
    """Adds a new expense to the list."""
    transaction = {"item": item_name, "cost": amount}
    expenses.append(transaction)
    print(f"Added: {item_name} at ${amount}")

def show_expenses():
    """Displays all recorded expenses."""
    print("\n--- Current Expense List ---")
    for item in expenses:
        print(f"- {item['item']}: ${item['cost']}")

def get_total():
    """Calculates and returns the total spending."""
    total = sum(item['cost'] for item in expenses)
    print(f"\nTotal Spent: ${total}")
    return total

# Main execution logic
if __name__ == "__main__":
    add_expense("Notebook", 5)
    add_expense("Coffee", 3)
    show_expenses()
    get_total()
