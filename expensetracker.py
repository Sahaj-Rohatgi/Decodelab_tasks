def expense_tracker():
    total_spent = 0.0
    
    print("--- Expense Tracker ---")
    print("Enter your expenses one by one.")
    print("Type 'done' when you are finished.\n")

    while True:
        user_input = input("Enter expense amount: ")
        
        if user_input.lower() == 'done':
            break
            
        try:
            new_expense = float(user_input)
            if new_expense < 0:
                print("Please enter a positive amount.")
                continue
                
            total_spent = total_spent + new_expense
            
        except ValueError:
            print("Invalid input. Please enter a numerical value.")

    print("----------------------------------")
    print(f"Total Spent: ${total_spent:.2f}")

if __name__ == "__main__":
    expense_tracker()