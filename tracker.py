# import 
import json
import argparse
from datetime import datetime


# H. (7b, top of the file, with the other imports) import datetime from the datetime module


# FUNCTION load_expenses():
#     open expenses.json for reading, json.load it, return the list
def load_expenses():
    try:
        with open("expenses.json", "r") as f:
            loaded = json.load(f)
        return loaded
    except FileNotFoundError:
        return[]

# G. (7a) In load_expenses(): put your current lines inside a try
#      try: open expenses.json, json.load it, return the list
#      except FileNotFoundError: return an empty list


# FUNCTION save_expenses(expenses):
#     open expenses.json for writing, json.dump the list into it (returns nothing)
def save_expenses(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=2)


# FUNCTION is_valid_date(text):
#      try: read text as a date with datetime.strptime and the pattern "%Y-%m-%d", then return True
#      except ValueError: return False
def is_valid_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False



# --- main code ---
# 1. create the parser and the subparsers (dest="command")
parser = argparse.ArgumentParser()


# 2. add an "add" subcommand with: amount (float), category, date, optional --note
subparser = parser.add_subparsers(dest="command", required=True)

expense_parser = subparser.add_parser("add")
expense_parser.add_argument("amount", type=float)
expense_parser.add_argument("category")
expense_parser.add_argument("date")
expense_parser.add_argument("--note")



# A. (before parse_args) add a "list" subcommand: it needs no arguments
list_parser = subparser.add_parser("list")

# C. (before parse_args) add a "delete" subcommand with one argument: number (an int)
delete_parser = subparser.add_parser("delete")
delete_parser.add_argument("position", type=int)

# E. (before parse_args) add a "summary" subcommand with: --month (required, e.g. 2026-12)
summary_parser = subparser.add_parser("summary")
summary_parser.add_argument("--month", required=True)

# 3. parse the args
args = parser.parse_args()



# 4. if the command is "add":
#      a. load the expenses
#      b. build a new expense dict using the args values (args.amount, ...)
#      c. append it, then save
#      d. print a confirmation, e.g. "Added. You now have 6 expenses."

if args.command == "add":
    if not is_valid_date(args.date):
        print(f"Bad date: {args.date}. Use YYYY-MM-DD, e.g. 2026-12-04.")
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

# J. (7b, first thing inside your add block)
#      if the date is NOT valid:
#          print e.g. "Bad date: 2026-13-01. Use YYYY-MM-DD, e.g. 2026-12-04."
#      else:
#          your existing add code (load, build, append, save, print), moved one level in



# B. (after your add block) elif the command is "list":
#      1. load the expenses
#      2. if the list is empty, print "No expenses yet."
#      3. else, loop through them with enumerate and print one line each, like:
#           #1  2026-12-12  groceries  $12.50  (bread and milk)
#           #7  2026-12-03  taxi  $20.00

elif args.command == "list":
    expenses = load_expenses()
    if expenses:
        for number, expense in enumerate(expenses, start=1):
            if expense['note']:
                print(f"#{number} {expense['date']} {expense['category']} ${expense['amount']:.2f} ({expense['note']})")
            else: 
                print(f"#{number} {expense['date']} {expense['category']} ${expense['amount']:.2f}")
    else:
        print("No expenses yet.")





# D. (after your list block) elif the command is "delete":
#      1. load the expenses
#      2. turn the # the user typed into a Python index
#      3. pop the expense at that index and store what pop hands back
#      4. save the expenses
#      5. print a confirmation using the removed expense, e.g.
#           Deleted #4: 2026-12-31 books $6.66. You now have 7 expenses.

elif args.command == "delete":
    expenses = load_expenses()
    expense_count = len(expenses)
    if args.position <1 or args.position>expense_count:
        print(f"No expense #{args.position}. You have {expense_count} expenses.")
    else:
        index = args.position - 1
        removed = expenses.pop(index)
        save_expenses(expenses)
        print(f"Deleted #{args.position} {removed['date']} {removed['category']} ${removed['amount']:.2f}. You now have {len(expenses)} expenses.")





# F. (after your delete block) elif the command is "summary":
#      1. load the expenses
#      2. make an empty dict for the totals
#      3. loop through the expenses:
#           if this expense's date starts with args.month:
#               if its category is already in the totals, add its amount to that total
#               else, put the category in the totals with its amount
#      4. if the totals are empty, print e.g. "No expenses in 2026-12." (use args.month)
#      5. else, print a heading, then loop through the totals with .items() and print one line each:
#           Summary for 2026-12
#           groceries: $12.50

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











# K. (7c, in your delete block, right after loading)
#      if the position is below 1 or above how many expenses there are:
#          print e.g. "No expense #99. You have 6 expenses."
#      else:
#          your existing delete code (index, pop, save, print), moved one level in