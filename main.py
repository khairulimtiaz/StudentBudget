from datetime import datetime

class Transaction:
    
    def __init__(self, category, date, amount, description):
            self.category = category
            self.date = date #datetime object, DD/MM/YYYY format, enforced by property tag
            self.amount = amount # float, Negative amount indicates expense, positive amount indicates refund/addition 
            self.description = description #string, maximum 100 words, enforced by property tag
    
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

    def spentAmount(self, transactions):
        spent = 0
        for t in transactions:
            if t.category is self and t.amount < 0:
                spent += abs(t.amount)
        return spent

    def getTransactions(self, transactions):
        return [t for t in transactions if t.category is self]
         

class User:
    def __init__(self):
        self.categories = []
        self.transactions = []
        self.monthly_income = 0

    def addTransaction(self, transaction):
        self.transactions.append(transaction)

    def addCategory(self, category):
        self.categories.append(category)       
            








    # dummy data 
def setupDummyData():
    user = User()
    user.monthly_income = 1200

    # create categories
    rent        = Category("Rent",          500)
    groceries   = Category("Groceries",     200)
    travel      = Category("Travel",        100)
    entertainment = Category("Entertainment", 80)
    savings     = Category("Savings",       200)
    misc        = Category("Miscellaneous", 120)

    # add categories to user
    for cat in [rent, groceries, travel, entertainment, savings, misc]:
        user.addCategory(cat)

    # add transactions
    transactions = [
        Transaction(rent,           "01/02/2026", -500,  "Monthly rent payment"),
        Transaction(groceries,      "03/02/2026", -45,   "Tesco weekly shop"),
        Transaction(groceries,      "10/02/2026", -32.5, "Sainsburys top up"),
        Transaction(groceries,      "17/02/2026", -28,   "Lidl shop"),
        Transaction(travel,         "04/02/2026", -20,   "TfL Oyster top up"),
        Transaction(travel,         "14/02/2026", -20,   "TfL Oyster top up"),
        Transaction(entertainment,  "07/02/2026", -12,   "Vue cinema ticket"),
        Transaction(entertainment,  "20/02/2026", -15,   "Bowling with friends"),
        Transaction(savings,        "01/02/2026", -100,  "Monthly savings transfer"),
        Transaction(misc,           "12/02/2026", -8.99, "Amazon purchase"),
        Transaction(groceries,      "05/02/2026", 10,    "Refund from Tesco"),  # refund example
    ]

    for t in transactions:
        user.transactions.append(t)

    return user



def displayCategoryDetail(category, transactions):
    categoryTransactions = category.getTransactions(transactions)

    print("\n" + category.name + " - TRANSACTIONS")
    print("Allocated: £" + str(category.allocatedAmount))
    print("Spent:     £" + str(category.spentAmount(transactions)))
    print("Remaining: £" + str(category.currentAmount(transactions)))
    print()

    if not categoryTransactions:
        print("No transactions recorded for this category.")
    else:
        for t in categoryTransactions:
            date_str = t.date.strftime("%d/%m/%Y")
            print(date_str + "  £" + str(t.amount) + "  " + t.description)
    print()



def categoriesScreen(user):
    while True:
        

        print("Enter a category number to see its transactions")
        print("Enter 0 to go back")
        print()

        for i, category in enumerate(user.categories, start=1):
            print(str(i) + ". " + category.name)

        print()
        userInput = input("Your choice: ").strip()

        if userInput == "0":
            print("Returning to dashboard...")
            break

        if not userInput.isdigit():
            print("Invalid input - please enter a number.")
            continue

        choice = int(userInput)

        if choice < 1 or choice > len(user.categories):
            print("Invalid choice - please enter a number between 1 and " + str(len(user.categories)))
            continue

        selectedCategory = user.categories[choice - 1]
        displayCategoryDetail(selectedCategory, user.transactions)

        input("Press Enter to go back...")

"""
main thing to understand from codebase:
- similar to how Java works, and how the Tetris assignment from term 1 was, we have a main class called User, the object of which stores all our core information

- we have two lists, categories and transactions
- List transactions stores objects of Class Transaction, with their date, amount, description, and category
- List categories stores objects of Class Category, with their name and allocated amount (i.e. total monthly allocation)

- to create a category, you can just do it simply by myNewCategory = Category("Groceries", 100000) 
- to create a transaction, you have to give details like the date, amount, description and the category object 
e.g myNewTransaction = Transaction(myNewCategory, "01/01/2026, -500, "my groceries for today")
- and then it should be appended to the transactions list

- see testing below for more information and examples
"""


    
#test\
user = setupDummyData()
categoriesScreen(user)
