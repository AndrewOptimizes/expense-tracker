# import json
import json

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


# --- main code (not indented, runs when you run the file) ---
# 1. call load_expenses() and store the result in a variable
records = load_expenses()

# 2. build ONE new expense dict
expenses_new = {
    "amount": 6.66,
    "category": "books",
    "date": "2026-12-31",
    "note": "fiction novels",
}

# 3. append it to the list
records.append(expenses_new)

# 4. call save_expenses(...) with the list
save_expenses(records)

# 5. print how many expenses there are now
print(len(records))






