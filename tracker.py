expenses = []


def add_expense():
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category: ")
    amount = float(input("Amount: "))
    note = input("Note: ")
    expenses.append({"date": date, "category": category, "amount": amount, "note": note})
    print("Expense added!")


def view_expenses():
    if not expenses:
        print("No expenses yet.")
        return
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['date']} - {expense['category']}: ${expense['amount']:.2f} ({expense['note']})")


def view_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total spent: ${total:.2f}")


def main():
    while True:
        print("\n1. Add expense")
        print("2. View expenses")
        print("3. View total")
        print("4. Exit")
        choice = input("Which one do you want to choose? : ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_total()
        elif choice == "4":
            print("Shutting down!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()