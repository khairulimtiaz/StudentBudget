def find_category(user, name):
    for category in user.categories:
        if category.name.lower() == name.lower():
            return category
    return None


def add_transaction(user):
    if len(user.categories) == 0:
        print("No categories available")
        return

    print("Categories:")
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
        print(f"Current amount in {category.name}: {category.currentAmount(user.transactions)}")
        check_spending_alerts(user)
    except ValueError as e:
        print(e)


def view_transactions(user):
    if len(user.transactions) == 0:
        print("No transactions recorded")
        return

    for i, transaction in enumerate(user.transactions, start=1):
        print(f"Transaction {i}")
        print(f"Category: {transaction.category.name}")
        print(f"Date: {transaction.date.strftime('%d/%m/%Y')}")
        print(f"Amount: {transaction.amount}")
        print(f"Description: {transaction.description}")
        print()


def check_spending_alerts(user):
    for category in user.categories:
        allocated = category.allocatedAmount
        current = category.currentAmount(user.transactions)
        spent = allocated - current

        if allocated > 0:
            ratio = spent / allocated
            if ratio >= 0.8:
                print(f"Alert: {category.name} is at {int(ratio * 100)}% of budget")


def reallocate_budget(user):
    if len(user.categories) < 2:
        print("Not enough categories to reallocate")
        return

    print("Categories:")
    for category in user.categories:
        print(category.name)

    from_category = None
    while from_category is None:
        name = input("Move money FROM: ").strip()
        from_category = find_category(user, name)
        if from_category is None:
            print("Category not found")

    to_category = None
    while to_category is None:
        name = input("Move money TO: ").strip()
        to_category = find_category(user, name)
        if to_category is None:
            print("Category not found")

    if from_category == to_category:
        print("Cannot transfer to the same category")
        return

    while True:
        try:
            amount = float(input("Amount to move: "))
            if amount <= 0:
                print("Amount must be positive")
                continue
            if amount > from_category.allocatedAmount:
                print("Not enough budget in source category")
                continue
            break
        except ValueError:
            print("Invalid number")

    from_category.allocatedAmount -= amount
    to_category.allocatedAmount += amount

    print("Reallocation successful")
    print(f"{from_category.name}: {from_category.allocatedAmount}")
    print(f"{to_category.name}: {to_category.allocatedAmount}")
