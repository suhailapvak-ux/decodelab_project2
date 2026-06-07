# DecodeLabs Internship Project 2 - Expense Tracker

## What It Does

The Expense Tracker is a command-line application that helps users track their daily expenses. It allows users to enter, view, and persist expense data to a JSON file. This project demonstrates fundamental programming patterns including the IPO (Input → Process → Output) model, accumulator patterns, defensive coding, and state persistence.

## Concepts Demonstrated

- **Input → Process → Output (IPO) Model**: Structured flow of user input, data processing, and formatted output
- **Accumulator Pattern**: Uses `total += expense_amount` to continuously sum expenses
- **Defensive Coding**: Try/except blocks catch invalid input (`ValueError`) gracefully without crashing
- **Sentinel Values**: Uses 'quit' as a sentinel value to gracefully exit the while loop
- **JSON Persistence**: Saves and loads expense data to/from `expenses.json` file
- **Data Structures**: Uses lists to store multiple expenses and dictionaries for JSON serialization

## How to Run

```bash
python expense_tracker.py
```

## Sample Interaction

```
==================================================
Welcome to the Expense Tracker
==================================================

--- Menu ---
1. Enter an expense amount
2. Type 'view' to see all expenses
3. Type 'save' to save expenses to file
4. Type 'load' to load expenses from file
5. Type 'quit' to exit and see total

Enter expense amount or command: 50.75
✓ Expense of $50.75 added. Running total: $50.75

--- Menu ---
1. Enter an expense amount
2. Type 'view' to see all expenses
3. Type 'save' to save expenses to file
4. Type 'load' to load expenses from file
5. Type 'quit' to exit and see total

Enter expense amount or command: 25.50
✓ Expense of $25.50 added. Running total: $76.25

--- Menu ---
1. Enter an expense amount
2. Type 'view' to see all expenses
3. Type 'save' to save expenses to file
4. Type 'load' to load expenses from file
5. Type 'quit' to exit and see total

Enter expense amount or command: view

--- All Expenses ---
1. $50.75
2. $25.50
Running Total: $76.25

--- Menu ---
1. Enter an expense amount
2. Type 'view' to see all expenses
3. Type 'save' to save expenses to file
4. Type 'load' to load expenses from file
5. Type 'quit' to exit and see total

Enter expense amount or command: save
✓ Expenses saved to expenses.json

--- Menu ---
1. Enter an expense amount
2. Type 'view' to see all expenses
3. Type 'save' to save expenses to file
4. Type 'load' to load expenses from file
5. Type 'quit' to exit and see total

Enter expense amount or command: quit

==================================================
FINAL TOTAL: $76.25
Total transactions: 2
==================================================
Thank you for using Expense Tracker!
```

## Features

- ✓ Add expenses with decimal precision (e.g., 50.75)
- ✓ View all expenses entered in current session
- ✓ Save expenses to JSON file for persistence
- ✓ Load expenses from JSON file
- ✓ Error handling for invalid input
- ✓ Running total display
- ✓ Transaction counter

## Author

**Suhail (suhailapvak)**  
DecodeLabs Internship - Project 2
