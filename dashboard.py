def dashboard(user):
    while True:
        print("\n===== Dashboard =====")
        print("Enter which screen to go to:")
        print("1. Categories")
        print("2. Transactions")
        
        choice = input("Enter your choice: ")
        if choice == "1":
            categories_screen(user)

        elif choice == "2":
            transactions_screen(user) #to be coded

        else:
            print("Invalid input. Please enter 1 or 2.")

def transactions_screen(user):
    while True:
        print("\n===== Transactions Screen =====")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Back to Dashboard")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_transaction(user)
        elif choice == "2":
            view_transactions(user)
        elif choice == "3":
            dashboard(user) 
        else:
            print("Invalid input. Please enter 1, 2, or 3.")
