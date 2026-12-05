# Expense Tracker


Add, list, delete and summarize expenses from the terminal to a json file


## Requirements
Python 3.14.7 or newer. No packages to install


## Setup

```console
$ git clone https://github.com/AndrewOptimizes/expense-tracker.git
$ cd expense-tracker
```


## Usage
Note: Lines starting with `$` are commands to type in the terminal (don't type the `$`).
The lines under them are what the tracker prints.

- add: creates a new entry with amount, category, date, and optional note

```console
$ python tracker.py add 4.50 coffee 2026-12-04 --note "latte"

Added. You now have 6 expenses.
```


- list: shows all the current entries, sorted by order they were added

```console
$ python tracker.py list

#1 2026-12-12 groceries $12.50 (bread and milk)
#2 2026-12-20 movies $25.00 (Movie - Dune)
#3 2026-12-31 books $6.66 (fiction novels)
#4 2026-12-03 snacks $3.25
#5 2026-12-15 books $9.99 (comic)
#6 2026-12-04 coffee $4.50 (latte)
```

- delete: removes the entry based on the position specified

```console
$ python tracker.py delete 6

Deleted #6 2026-12-04 coffee $4.50. You now have 5 expenses.
```


- summary: Gives a total amount for each category based on YYYY-MM given

```console
$ python tracker.py summary --month "2026-12" 

Summary for 2026-12
groceries : $12.50
movies : $25.00
books : $16.65
snacks : $3.25
```


##  Friendly errors

- adding entries with incorrect dates
```console
$ python tracker.py add 5 coffee 2026-13-01

Bad date: 2026-13-01. Use YYYY-MM-DD, e.g. 2026-12-04.
```

- deleting entries that don't exist
```console
$ python tracker.py delete 99

No expense #99. You have 5 expenses.
```

- expenses.json file is missing 
```console
$ python tracker.py list

No expenses yet.
```


## Data

Expenses are saved in expenses.json, which git ignores