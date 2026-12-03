# 0. import the json module
import json

# 1. build expense 1 as a dict (4 keys: amount, category, date, note)
expense1 = {
    "amount": 12.50,
    "category": "groceries",
    "date": "2026-12-12",
    "note": "bread and milk"
}
# 2. build expense 2 as a dict
expense2 = {
    "amount": 25.00,
    "category": "movies",
    "date": "2026-12-20",
    "note": "Movie - Dune"
}
# 3. make an empty list, then append both expenses
expenses = []
expenses.append(expense1)
expenses.append(expense2)

# 4. SAVE: open expenses.json for writing and json.dump the list into it
with open("expenses.json", "w") as f:
    json.dump(expenses, f, indent=2)

# 5. LOAD: open expenses.json for reading and json.load it into a new variable
with open("expenses.json", "r") as f:
    loaded = json.load(f)

# 6. print how many expenses were loaded
print(len(loaded))

# 7. print the category of the second loaded expense
print(loaded[1]["category"])

