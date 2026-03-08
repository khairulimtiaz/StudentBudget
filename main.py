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

         

class User:
    def __init__(self):
        self.categories = []
        self.transactions = []
        self.monthly_income = 0
            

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


    
#testing

myUser = User()
RentCategory = Category("Rent", 1000)
myUser.categories.append(RentCategory)
myTransaction = Transaction(RentCategory, "1/02/2026", -100, "my rent for feb!!")
myTransaction2 = Transaction(RentCategory, "1/03/2026", -100, "my rent for march!!")
myUser.transactions.append(myTransaction)
myUser.transactions.append(myTransaction2)



print(myTransaction.amount)
print(myUser.transactions[0].category.name)
print(myUser.categories[0].currentAmount(myUser.transactions))
