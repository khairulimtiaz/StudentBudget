from datetime import datetime

class Transaction:
    def __init__(self, category, date, amount, description):
        self.category = category
        self.date = date
        self.amount = amount
        self.description = description

    @property
    def description(self):
        return self._description
    
    @description.setter
    def description(self, value):
        words = value.strip().split()
        if len(words) > 100:
            raise ValueError("Description cannot be more than 100 words")
        self._description = value
    
    @property
    def date(self):
        return self._date 
    
    @date.setter 
    def date(self, value):
        try:
            parsedDate = datetime.strptime(value, "%d/%m/%Y")
        except ValueError:
            raise ValueError("Date must be in DD/MM/YYYY format")
        
        if parsedDate > datetime.now():
            raise ValueError("Date cannot be in the future")
        
        self._date = parsedDate


class Category:
    def __init__(self, name, allocatedAmount):
        self.name = name
        self.allocatedAmount = allocatedAmount
    
    def currentAmount(self, transactions):
        currentAmount = self.allocatedAmount
        for t in transactions:
            if t.category is self:
                currentAmount += t.amount
        return currentAmount


class User:
    def __init__(self):
        self.categories = []
        self.transactions = []
        self.monthly_income = 0


def find_category(user, name):
    for category in user.categories:
        if category.name.lower() == name.lower():
            return category
    return None


def add_category(user):
    print("\n--- Add Category ---")
    while True:
        name = input("Enter category name: ").strip()
        if name == "":
            print("Category name cannot be empty")
            continue
        if find_category(user, name) is not None:
            print("Category already exists")
            continue
        break

    while True:
        try:
            allocated_amount = float(input("Enter allocated amount: "))
            if allocated_amount < 0:
                print("Allocated amount cannot be negative")
                continue
            break
        except ValueError:
            print("Please enter a valid number")

    category = Category(name, allocated_amount)
    user.categories.append(category)
    print("Category added successfully")


def view_categories(user):
    print("\n--- Categories Screen ---")
    if len(user.categories) == 0:
        print("No categories available")
        return

    for i, category in enumerate(user.categories, start=1):
        print(f"{i}. {category.name}")
        print(f"Allocated amount: {category.allocatedAmount}")
        print(f"Current amount: {category.currentAmount(user.transactions)}")
        print()


def add_transaction(user):
    print("\n--- Add Transaction ---")
    if len(user.categories) == 0:
        print("No categories available")
        return

    print("Available categories:")
    for category in user.categories:
        print(category.name)

    while True:
        category_name = input("Enter category name: ").strip()
        category = find_category(user, category_name)
        if category is None:
            print("Category not found")
        else:
            break

    date = input("Enter date (DD/MM/YYYY): ").strip()

    while True:
        try:
            amount = float(input("Enter amount (negative for expense, positive for refund): "))
            if amount == 0:
                print("Amount cannot be zero")
                continue
            break
        except ValueError:
            print("Please enter a valid number")

    description = input("Enter description: ").strip()

    try:
        transaction = Transaction(category, date, amount, description)
        user.transactions.append(transaction)
        print("Transaction added successfully")
        print(f"Updated amount in {category.name}: {category.currentAmount(user.transactions)}")
    except ValueError as e:
        print(e)


def view_transactions(user):
    print("\n--- View Transactions ---")
    if len(user.transactions) == 0:
        print("No transactions recorded")
        return

    for i, transaction in enumerate(user.transactions, start=1):
        print(f"{i}. Category: {transaction.category.name}")
        print(f"Date: {transaction.date.strftime('%d/%m/%Y')}")
        print(f"Amount: {transaction.amount}")
        print(f"Description: {transaction.description}")
        print()


def transactions_screen(user):
    while True:
        print("\n--- Transactions Screen ---")
        print("1. Add transaction")
        print("2. View transactions")
        print("3. Back")

        choice = input("Select option: ").strip()

        if choice == "1":
            add_transaction(user)
        elif choice == "2":
            view_transactions(user)
        elif choice == "3":
            break
        else:
            print("Invalid option")


def categories_screen(user):
    while True:
        print("\n--- Categories Screen ---")
        print("1. View categories")
        print("2. Add category")
        print("3. Back")

        choice = input("Select option: ").strip()

        if choice == "1":
            view_categories(user)
        elif choice == "2":
            add_category(user)
        elif choice == "3":
            break
        else:
            print("Invalid option")


def dashboard(user):
    while True:
        print("\n--- Dashboard ---")
        print("1. Categories")
        print("2. Transactions")
        print("3. Exit")

        choice = input("Enter which screen to go to: ").strip()

        if choice == "1":
            categories_screen(user)
        elif choice == "2":
            transactions_screen(user)
        elif choice == "3":
            print("Exiting app")
            break
        else:
            print("Invalid input")


myUser = User()
myUser.categories.append(Category("Rent", 1000))
myUser.categories.append(Category("Groceries", 300))
myUser.categories.append(Category("Travel", 150))
dashboard(myUser)
