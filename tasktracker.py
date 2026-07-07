my_tasks = []

print("Welcome to the Python Task Tracker!")

while True:
    print("\n--- Main Menu ---")
    print("1. Add a new task")
    print("2. View my tasks")
    print("3. Exit program")
    
    choice = input("Enter your choice (1, 2, or 3): ")
    
    if choice == '1':
        new_task = input("What task would you like to add? ")
        my_tasks.append(new_task)
        print(f"Success! '{new_task}' has been added to your list.")
        
    elif choice == '2':
        if len(my_tasks) == 0:
            print("Your task list is currently empty.")
        else:
            print("\n--- Your To-Do List ---")
            for task in my_tasks:
                print(f"- {task}")
            print("-----------------------")
            
    elif choice == '3':
        print("Goodbye! Good luck checking off those tasks!")
        break
        
    else:
        print("Invalid choice. Please type 1, 2, or 3.")