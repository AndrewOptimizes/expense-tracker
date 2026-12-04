# import 
import json
import argparse

# FUNCTION load_expenses():
#     open expenses.json for reading, json.load it, return the list
def load_expenses():
    with open("expenses.json", "r") as f:
        loaded = json.load(f)
    return loaded


# FUNCTION save_expenses(expenses):
#     open expenses.json for writing, json.dump the list into it (returns nothing)
def save_expenses(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=2)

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

# 3. parse the args
args = parser.parse_args()



# 4. if the command is "add":
#      a. load the expenses
#      b. build a new expense dict using the args values (args.amount, ...)
#      c. append it, then save
#      d. print a confirmation, e.g. "Added. You now have 6 expenses."

if args.command == "add":
    loaded = load_expenses()
    new_expense = {
        "amount": args.amount,
        "category": args.category,
        "date": args.date,
        "note": args.note,
    }
    loaded.append(new_expense)
    save_expenses(loaded)
    expense_count = len(loaded)
    print(f"Added. You now have {expense_count} expenses.")




