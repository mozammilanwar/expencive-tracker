# Personal Expense Tracker (CLI)

## Features
- Add, view, update, delete expenses
- Save data in `expenses.json`
- Categories support (food, travel, bills, etc.)
- Summary reports:
  - Total spent
  - Group by category
  - Group by month
- Basic validation (date format, numeric amount)

## Requirements
- Python 3.x

## How to Run
```bash
python expense_tracker.py
cd "C:\Users\MOZAMMIL ANWAR\Pictures\expense-tracker"
Run the program:
py expense_tracker.py

Sample Inputs/Outputs

Add Expense:
Enter amount: 250
Enter date (YYYY-MM-DD): 2025-10-04
Enter note: Groceries
Enter category: food
 Expense added successfully!
View Expenses:
ID | Date       | Amount    | Category       | Note
1  | 2025-10-04 | ₹250.0    | food           | Groceries
Summary Report:

 Total Spent: ₹250.0
 Spending by Category:
 - food: ₹250.0
 Spending by Month:
 - 2025-10: ₹250.0
