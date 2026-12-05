"""Expense tracker: add, list, delete and summarize expenses from the terminal."""
import json
import argparse
from datetime import datetime


def load_expenses():
    try:
        with open("expenses.json", "r") as f:
            loaded = json.load(f)
        return loaded
    except FileNotFoundError:
        return []  # a missing file just means no expenses yet

def save_expenses(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=2)

def is_valid_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


parser = argparse.ArgumentParser()

subparser = parser.add_subparsers(dest="command", required=True)

expense_parser = subparser.add_parser("add")
expense_parser.add_argument("amount", type=float)
expense_parser.add_argument("category")
expense_parser.add_argument("date")
expense_parser.add_argument("--note")

list_parser = subparser.add_parser("list")

delete_parser = subparser.add_parser("delete")
delete_parser.add_argument("position", type=int)

summary_parser = subparser.add_parser("summary")
summary_parser.add_argument("--month", required=True)

args = parser.parse_args()


if args.command == "add":
    if not is_valid_date(args.date):
        print(f"Bad date: {args.date}. Use YYYY-MM-DD, e.g. 2026-12-04.")  # Incorrect dates don't belong in the list
    else:
        expenses = load_expenses()
        new_expense = {
            "amount": args.amount,
            "category": args.category,
            "date": args.date,
            "note": args.note,
        }
        expenses.append(new_expense)
        save_expenses(expenses)    
        expense_count = len(expenses)
        print(f"Added. You now have {expense_count} expenses.")

elif args.command == "list":
    expenses = load_expenses()
    if expenses:
        for number, expense in enumerate(expenses, start=1):  # user starts counting list with 1 instead of 0
            if expense['note']:
                print(f"#{number} {expense['date']} {expense['category']} ${expense['amount']:.2f} ({expense['note']})")
            else: 
                print(f"#{number} {expense['date']} {expense['category']} ${expense['amount']:.2f}")
    else:
        print("No expenses yet.")

elif args.command == "delete":
    expenses = load_expenses()
    expense_count = len(expenses)
    if args.position < 1 or args.position > expense_count:  # User may input incorrect positions for deletion
        print(f"No expense #{args.position}. You have {expense_count} expenses.")
    else:
        index = args.position - 1
        removed = expenses.pop(index)
        save_expenses(expenses)
        print(f"Deleted #{args.position} {removed['date']} {removed['category']} ${removed['amount']:.2f}. You now have {len(expenses)} expenses.")

elif args.command == "summary":
    expenses = load_expenses()
    totals = {}
    for expense in expenses:
        if expense['date'].startswith(args.month):
            category = expense['category']
            if category in totals:
                totals[category] += expense['amount']
            else:
                totals[category] = expense['amount']
        
    if totals:
        print(f"Summary for {args.month}")
        for category, amount in totals.items():
            print(f"{category} : ${amount:.2f}")
    else:
        print(f"No expenses in {args.month}.")