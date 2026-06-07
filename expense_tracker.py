import json
import os

def main():
    """
    Main function for the Expense Tracker application.
    Follows IPO Model: Input → Process → Output
    Demonstrates: Accumulator Pattern, Sentinel Values, Defensive Coding, JSON Persistence
    """
    
    # ===== INITIALIZATIONS (Before the Loop) =====
    # Initialize total OUTSIDE the loop - this is the accumulator pattern
    total = 0.0
    
    # List to store all expenses entered
    expenses = []
    
    print("=" * 50)
    print("Welcome to the Expense Tracker")
    print("=" * 50)
    
    # ===== INPUT PHASE: While True Loop with Sentinel Value =====
    # Sentinel value: 'quit' is used to gracefully exit the loop
    while True:
        print("\n--- Menu ---")
        print("1. Enter an expense amount")
        print("2. Type 'view' to see all expenses")
        print("3. Type 'save' to save expenses to file")
        print("4. Type 'load' to load expenses from file")
        print("5. Type 'quit' to exit and see total")
        
        user_input = input("\nEnter expense amount or command: ").strip().lower()
        
        # ===== SENTINEL VALUE CHECK =====
        # Check for sentinel value 'quit' to exit gracefully
        if user_input == 'quit':
            break
        
        # ===== MENU OPTIONS =====
        # View all expenses entered so far
        if user_input == 'view':
            if expenses:
                print("\n--- All Expenses ---")
                for i, expense in enumerate(expenses, 1):
                    print(f"{i}. ${expense:.2f}")
                print(f"Running Total: ${total:.2f}")
            else:
                print("\nNo expenses recorded yet.")
            continue
        
        # Save expenses and total to JSON file
        if user_input == 'save':
            try:
                data = {
                    "total": total,
                    "expenses": expenses
                }
                with open("expenses.json", "w") as file:
                    json.dump(data, file, indent=4)
                print("\n✓ Expenses saved to expenses.json")
            except Exception as e:
                print(f"\n✗ Error saving file: {e}")
            continue
        
        # Load expenses and total from JSON file
        if user_input == 'load':
            try:
                if os.path.exists("expenses.json"):
                    with open("expenses.json", "r") as file:
                        data = json.load(file)
                        total = data.get("total", 0.0)
                        expenses = data.get("expenses", [])
                    print("\n✓ Expenses loaded from expenses.json")
                    print(f"Loaded Total: ${total:.2f}")
                    print(f"Loaded {len(expenses)} expense(s)")
                else:
                    print("\n✗ File 'expenses.json' not found.")
            except Exception as e:
                print(f"\n✗ Error loading file: {e}")
            continue
        
        # ===== DEFENSIVE CODING: Try/Except for ValueError =====
        # Catch invalid input like "ten", "abc", etc.
        try:
            expense_amount = float(user_input)
            
            # Validate that expense is not negative
            if expense_amount < 0:
                print("Invalid Data. Please enter a positive number.")
                continue
            
            # ===== PROCESS PHASE: Accumulator Pattern =====
            # Add new expense to total using accumulator pattern: total += expense_amount
            total += expense_amount
            
            # Store the expense in the list
            expenses.append(expense_amount)
            
            # ===== OUTPUT PHASE: Confirm the transaction =====
            print(f"✓ Expense of ${expense_amount:.2f} added. Running total: ${total:.2f}")
        
        except ValueError:
            # Handle invalid input gracefully without crashing
            print("Invalid Data. Please enter a number.")
            continue
    
    # ===== FINAL OUTPUT: Display Summary =====
    # Print final total when sentinel value 'quit' is triggered
    print("\n" + "=" * 50)
    print("FINAL TOTAL: ${:.2f}".format(total))
    print("Total transactions: {}".format(len(expenses)))
    print("=" * 50)
    print("Thank you for using Expense Tracker!")


# ===== ENTRY POINT =====
# Use standard Python entry point pattern
if __name__ == "__main__":
    main()
