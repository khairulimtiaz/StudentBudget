from model import User, Category, Transaction
from controller import AppController
from saveData import load


def setupDummyData():
    user = User()
    user.monthly_income = 1200

    # create categories
    rent = Category("Rent", 500)
    groceries = Category("Groceries", 200)
    travel = Category("Travel", 100)
    entertainment = Category("Entertainment", 80)
    savings = Category("Savings", 200)
    misc = Category("Miscellaneous", 120)

    for cat in [rent, groceries, travel, entertainment, savings, misc]:
        user.addCategory(cat)

    # add transactions
    transactions = [
        Transaction(rent, "01/02/2026", -500, "Monthly rent payment"),
        Transaction(groceries, "03/02/2026", -45, "Tesco weekly shop"),
        Transaction(groceries, "10/02/2026", -32.5, "Sainsburys top up"),
        Transaction(groceries, "17/02/2026", -28, "Lidl shop"),
        Transaction(travel, "04/02/2026", -20, "TfL Oyster top up"),
        Transaction(travel, "14/02/2026", -20, "TfL Oyster top up"),
        Transaction(entertainment, "07/02/2026", -12, "Vue cinema ticket"),
        Transaction(entertainment, "20/02/2026", -15, "Bowling with friends"),
        Transaction(savings, "01/02/2026", -100, "Monthly savings transfer"),
        Transaction(misc, "12/02/2026", -8.99, "Amazon purchase"),
        Transaction(groceries, "05/02/2026", 10, "Refund from Tesco"),
    ]

    for t in transactions:
        user.addTransaction(t)

    return user


user = load()

if user is None: 
    #onboarding logic goes here
    user = setupDummyData()

app = AppController(user)
app.mainloop()