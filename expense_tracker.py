'''################################################## EXPENSE TRACKER ##################################################'''
from datetime import date
expenses = []
def add_expense(expense):
    expenses.append(expense)
    print(f"Expense '{expense}' added successfully.")
    return expenses
#print(add_expense({"category": "groceries", "amount": 50, "date": "2023-09-15", "note": "Weekly shop"}))

def today_spending():
    today = date.today().isoformat()
    return sum(expense['amount'] for expense in expenses if expense['date'] == today)

def category_spending():
    category = input("Enter the category to calculate spending: ")
    return sum(expense['amount'] for expense in expenses if expense['category'] == category)

def save_expenses_to_file(filename="expenses.txt"):
    with open(filename, 'w') as file:
        for expense in expenses:
            file.write(f"{expense['category']},{expense['amount']},{expense['date']},{expense['note']}\n")

while True:
    print("\nExpense Tracker Menu:")
    print("1. Add Expense")
    print("2. View Today's Spending")
    print("3. View Spending by Category")
    print("4. Save Expenses to File")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        category = input("Enter expense category: ")
        amount = float(input("Enter expense amount: "))
        note = input("Enter expense note (optional): ")
        add_expense({
            "category": category,
            "amount": amount,
            "date": date.today().isoformat(),
            "note": note,
        })
    elif choice == '2':
        total_today = today_spending()
        print(f"Total spending today: ${total_today:.2f}")
    elif choice == '3':
        total_category = category_spending()
        print(f"Total spending in this category: ${total_category:.2f}")
    elif choice == '4':
        save_expenses_to_file()
        print("Expenses saved to file successfully.")
    elif choice == '5':
        print("Exiting Expense Tracker. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
    