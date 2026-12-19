# CLI Expense Tracker

A small command-line app in Python for keeping track of personal expenses. Expenses are stored in a CSV file and handled with pandas.

## Features
- Add an expense (name, amount, currency, category)
- View all saved expenses
- Delete an expense by its name
- Input validation: positive amounts, euro or dollar currency, and one of three categories (Food, Entertainment, Misc.)

## Requirements
- Python 3
- pandas

## Usage
```
pip install pandas
python expense_tracker.py
```
Then press `A` to add, `B` to view, `C` to delete, or `Q` to quit.

## Files
- `expense_tracker.py` - the app
- `expense_db.csv` - the expense data (columns: Food, Amount, Currency, Category)
