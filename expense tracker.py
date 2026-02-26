# ================================
# Expense Tracker Project
# ================================

expenses = []  # List to store all expenses


def show_menu():
    print("\n===== EXPENSE TRACKER MENU =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. Exit")


def add_expense():
    date = input("Enter expense date (DD-MM-YYYY): ")
    category = input("Enter category (Food, Travel, Makeup, Books): ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("❌ Invalid amount. Please enter a number.")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    print("✅ Expense added successfully.")


def view_expenses():
    if not expenses:
        print("❌ No expenses recorded yet.")
        return

    print("\n===== ALL EXPENSES =====")
    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Description: {expense['description']} | "
            f"Amount: ₹{expense['amount']}"
        )


def view_total_spending():
    total = sum(expense["amount"] for expense in expenses)
    print(f"\n💰 Total Spending: ₹{total}")


def main():
    print("Welcome to Expense Tracker")

    while True:
        show_menu()

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("❌ Please enter a valid number.")
            continue

        if choice == 1:
            add_expense()
        elif choice == 2:
            view_expenses()
        elif choice == 3:
            view_total_spending()
        elif choice == 4:
            print("Thank you for using Expense Tracker. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


# Run the program
main()
