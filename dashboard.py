def dashboard(user):
    while True:
        print("\n===== Dashboard =====")
        print("Enter which screen to go to:")
        print("1. Categories")
        print("2. Transactions")
        
        choice = input("Enter your choice: ")
        if choice == "1":
            categories_screen(user) #to be coded

        elif choice == "2":
            transactions_screen(user) #to be coded

        else:
            print("Invalid input. Please enter 1 or 2.")
