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
        self.income_source: str | None = None

    def addTransaction(self, transaction):
        self.transactions.append(transaction)

    def addCategory(self, category):
        self.categories.append(category)

    def findCategory(self, name):
        for category in self.categories:
            if category.name.lower() == name.lower():
                return category
        return None

    def totalSpent(self):
        total = 0
        for t in self.transactions:
            if t.amount < 0:
                total += abs(t.amount)
        return total

    def totalAllocated(self):
        total = 0
        for cat in self.categories:
            total += cat.allocatedAmount
        return total

    def availableToBudget(self):
        return self.monthly_income - self.totalAllocated()

    def recentTransactions(self, limit=5):
        sortedList = sorted(self.transactions, key=lambda t: t.date, reverse=True)
        return sortedList[:limit]