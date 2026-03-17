def displayTransactionsMenu():
    print("\n===== Transactions Screen =====")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Back to Dashboard")

    choice = input("Enter your choice: ").strip()
    return choice


def getTransactionInput(categoryNames):
    print("\nCategories:")
    for i, name in enumerate(categoryNames, start=1):
        print(str(i) + ". " + name)

    categoryChoice = input("Enter category number: ").strip()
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

    return {
        "category_choice": categoryChoice,
        "date": date,
        "amount": amount,
        "description": description
    }


def displayAllTransactions(transactions):
    if not transactions:
        print("\nNo transactions recorded")
        return

    for i, t in enumerate(transactions, start=1):
        print(f"\nTransaction {i}")
        print(f"Category: {t['category_name']}")
        print(f"Date: {t['date']}")
        print(f"Amount: {t['amount']}")
        print(f"Description: {t['description']}")
    print()


def displaySuccess(message):
    print(message)


def displayError(message):
    print(message)