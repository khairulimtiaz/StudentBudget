from views.dashboard import displayDashboard
from views.categories_screen import displayCategoriesList, displayCategoryDetail
from views.transactions_screen import (
    displayTransactionsMenu,
    getTransactionInput,
    displayAllTransactions,
    displaySuccess,
    displayError,
)
from model import Transaction


def start(user):
    showDashboard(user)


def showDashboard(user):
    while True:
        choice = displayDashboard()

        if choice == "1":
            categoriesScreen(user)
        elif choice == "2":
            transactionsScreen(user)
        else:
            print("Invalid input. Please enter 1 or 2.")


def categoriesScreen(user):
    while True:
        # convert model objects to plain dicts for the view
        categoryData = []
        for cat in user.categories:
            categoryData.append({"name": cat.name})

        choice = displayCategoriesList(categoryData)

        if choice == "0":
            break

        if not choice.isdigit():
            print("Invalid input - please enter a number.")
            continue

        choiceNum = int(choice)

        if choiceNum < 1 or choiceNum > len(user.categories):
            print("Invalid choice - please enter a number between 1 and " + str(len(user.categories)))
            continue

        selectedCategory = user.categories[choiceNum - 1]
        categoryDetail(user, selectedCategory)


def categoryDetail(user, category):
    # convert transactions to plain dicts for the view
    transactionData = []
    for t in category.getTransactions(user.transactions):
        transactionData.append({
            "date": t.date.strftime("%d/%m/%Y"),
            "amount": t.amount,
            "description": t.description,
        })

    displayCategoryDetail(
        name=category.name,
        allocated=category.allocatedAmount,
        spent=category.spentAmount(user.transactions),
        remaining=category.currentAmount(user.transactions),
        transactions=transactionData,
    )


def transactionsScreen(user):
    while True:
        choice = displayTransactionsMenu()

        if choice == "1":
            recordTransaction(user)
        elif choice == "2":
            viewAllTransactions(user)
        elif choice == "3":
            break
        else:
            print("Invalid input. Please enter 1, 2, or 3.")


def recordTransaction(user):
    if len(user.categories) == 0:
        displayError("No categories available")
        return

    categoryNames = [cat.name for cat in user.categories]
    inputData = getTransactionInput(categoryNames)

    # find the category object from the number
    choiceStr = inputData["category_choice"]
    if not choiceStr.isdigit():
        displayError("Invalid input - please enter a number.")
        return
 
    choiceNum = int(choiceStr)
    if choiceNum < 1 or choiceNum > len(user.categories):
        displayError("Invalid choice - please enter a number between 1 and " + str(len(user.categories)))
        return
 
    category = user.categories[choiceNum - 1]
 

    # try to create and store the transaction
    try:
        transaction = Transaction(
            category,
            inputData["date"],
            inputData["amount"],
            inputData["description"],
        )
        user.addTransaction(transaction)
        displaySuccess("Transaction added successfully")
        displaySuccess(f"Current amount in {category.name}: {category.currentAmount(user.transactions)}")
    except ValueError as e:
        displayError(str(e))


def viewAllTransactions(user):
    transactionData = []
    for t in user.transactions:
        transactionData.append({
            "category_name": t.category.name,
            "date": t.date.strftime("%d/%m/%Y"),
            "amount": t.amount,
            "description": t.description,
        })

    displayAllTransactions(transactionData)