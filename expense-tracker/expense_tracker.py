import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

# ------------------ Data Helpers ------------------
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            data = f.read().strip()
            if not data:
                return []
            return json.loads(data)
        except json.JSONDecodeError:
            return []  # fallback if file is empty or corrupted

def save_data(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4)

def next_id(expenses):
    if not expenses:
        return 1
    return max(exp["id"] for exp in expenses) + 1

# ------------------ CRUD Operations ------------------
def add_expense():
    try:
        amount = float(input("Enter amount: "))
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")  # validate date
        note = input("Enter note: ")
        category = input("Enter category (food/travel/bills/etc.): ").strip().lower() or "uncategorized"

        expenses = load_data()
        expense = {
            "id": next_id(expenses),
            "amount": round(amount, 2),
            "date": date,
            "note": note,
            "category": category
        }
        expenses.append(expense)
        save_data(expenses)
        print(" Expense added successfully!\n")
    except ValueError:
        print(" Invalid input. Amount or date format is incorrect.\n")

def view_expenses():
    expenses = load_data()
    if not expenses:
        print("No expenses recorded yet.\n")
        return
    print("\nID | Date       | Amount    | Category       | Note")
    print("---+------------+-----------+----------------+----------------")
    for exp in expenses:
        print(f"{exp['id']:>2} | {exp['date']} | ₹{exp['amount']:<8} | {exp['category']:<14} | {exp['note']}")
    print()

def update_expense():
    expenses = load_data()
    if not expenses:
        print("No expenses to update.\n")
        return
    try:
        exp_id = int(input("Enter expense ID to update: "))
        for exp in expenses:
            if exp["id"] == exp_id:
                amt = input(f"Enter new amount [{exp['amount']}]: ")
                if amt.strip(): exp["amount"] = round(float(amt), 2)

                date_in = input(f"Enter new date [{exp['date']}]: ")
                if date_in.strip(): datetime.strptime(date_in, "%Y-%m-%d"); exp["date"] = date_in

                note_in = input(f"Enter new note [{exp['note']}]: ")
                if note_in.strip(): exp["note"] = note_in

                cat_in = input(f"Enter new category [{exp['category']}]: ")
                if cat_in.strip(): exp["category"] = cat_in.strip().lower()

                save_data(expenses)
                print(" Expense updated successfully!\n")
                return
        print(" Expense ID not found.\n")
    except ValueError:
        print(" Invalid input.\n")

def delete_expense():
    expenses = load_data()
    if not expenses:
        print("No expenses to delete.\n")
        return
    try:
        exp_id = int(input("Enter expense ID to delete: "))
        new_expenses = [exp for exp in expenses if exp["id"] != exp_id]
        if len(new_expenses) == len(expenses):
            print(" Expense ID not found.\n")
        else:
            save_data(new_expenses)
            print(" Expense deleted successfully!\n")
    except ValueError:
        print(" Invalid input.\n")

# ------------------ Reports ------------------
def show_summary():
    expenses = load_data()
    if not expenses:
        print("No expenses yet.\n")
        return
    
    total = sum(exp["amount"] for exp in expenses)
    print(f"\n Total Spent: ₹{round(total,2)}")
    
    # Group by category
    categories = {}
    for exp in expenses:
        cat = exp["category"]
        categories[cat] = categories.get(cat, 0) + exp["amount"]
    print("\n Spending by Category:")
    for cat, amt in categories.items():
        print(f" - {cat}: ₹{round(amt,2)}")
    
    # Group by month
    months = {}
    for exp in expenses:
        month = exp["date"][:7]  # YYYY-MM
        months[month] = months.get(month, 0) + exp["amount"]
    print("\n🗓 Spending by Month:")
    for m, amt in sorted(months.items()):
        print(f" - {m}: ₹{round(amt,2)}")
    print()

# ------------------ CLI Menu ------------------
def main():
    while True:
        print("==== Personal Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Show Summary Report")
        print("6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            show_summary()
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print(" Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
