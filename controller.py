''''
general structure:

- show dashboard screen 
    - function is called at the start of the app
    - will have to call Model, to get information like: monthly income, available to budget, total spent, categories, spending in each category, and "recent" transactions
    - View will receive monthly income, available to budget, total spent as integers
    

- record transaction
   - function is called when the View tells us that user pressed "Add Expense" button
   - View provides us with amount of expense, category, description, and date
   - Controller will call add_transaction function in Model to store all this data, returns 1 if successful, View can then display a "Added successfully!" message
   - to-do: decide how exceptions are handled (e.g user entered a date in the future), model will throw an exception, controller receives it, throws it to View, view then displays the error to user and asks them to enter again?
   
- Categories Screen
    - function is called when View tells us that user pressed on a Category name from the Dashboard
    - calls Model to get transactions only for that category (e.g by getCategory method in the model), sends it to View as a list

- Transactions Screen
    - function is maybe called when user presses a button on the sidebar?
    - calls Model to get details of all transactions from all categories
'''

import customtkinter as ctk
from model import Transaction
from views.dashboard import DashboardView
from views.categories_screen import CategoriesView
from views.transactions_screen import TransactionsView


class AppController(ctk.CTk):
    """Main application window. Manages switching between screens and all logic."""

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.title("StudentBudget")
        self.geometry("900x700")

        # container that holds all screens
        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)

        # create all screens
        self.dashboardView = DashboardView(self.container, self)
        self.categoriesView = CategoriesView(self.container, self)
        self.transactionsView = TransactionsView(self.container, self)

        # start on dashboard
        self.showDashboardScreen()

    # --- screen switching ---

    def showDashboardScreen(self):
        self.categoriesView.pack_forget()
        self.transactionsView.pack_forget()
        self.dashboardView.pack(fill="both", expand=True)
        self.refreshDashboard()

    def showCategoriesScreen(self):
        self.dashboardView.pack_forget()
        self.transactionsView.pack_forget()
        self.categoriesView.pack(fill="both", expand=True)
        self.refreshCategories()

    def showTransactionsScreen(self):
        self.dashboardView.pack_forget()
        self.categoriesView.pack_forget()
        self.transactionsView.pack(fill="both", expand=True)
        self.refreshTransactions()

    # --- dashboard logic ---

    def refreshDashboard(self):
        # summary
        self.dashboardView.updateSummary(
            self.user.monthly_income,
            self.user.totalSpent(),
            self.user.availableToBudget(),
        )

        # category dropdown
        categoryNames = [cat.name for cat in self.user.categories]
        self.dashboardView.updateCategoryDropdown(categoryNames)

        # categories box
        categoryData = []
        for cat in self.user.categories:
            categoryData.append({
                "name": cat.name,
                "allocated": cat.allocatedAmount,
                "spent": cat.spentAmount(self.user.transactions),
                "remaining": cat.currentAmount(self.user.transactions),
            })
        self.dashboardView.updateCategoriesBox(categoryData)

        # recent transactions
        recentData = []
        for t in self.user.recentTransactions(5):
            recentData.append({
                "description": t.description,
                "category_name": t.category.name,
                "date": t.date.strftime("%d/%m/%Y"),
                "amount": t.amount,
            })
        self.dashboardView.updateTransactionsBox(recentData)

    def addExpenseFromDashboard(self, data):
        """Called when user clicks Add Expense on the dashboard."""
        self._processTransaction(data, self.dashboardView)

    # --- categories logic ---

    def refreshCategories(self):
        categoryData = []
        for cat in self.user.categories:
            categoryData.append({
                "name": cat.name,
                "allocated": cat.allocatedAmount,
                "spent": cat.spentAmount(self.user.transactions),
                "remaining": cat.currentAmount(self.user.transactions),
            })
        self.categoriesView.displayCategories(categoryData)

    def showCategoryDetail(self, categoryName):
        """Called when user clicks View Transactions on a category card."""
        category = self.user.findCategory(categoryName)
        if category is None:
            return

        transactionData = []
        for t in category.getTransactions(self.user.transactions):
            transactionData.append({
                "date": t.date.strftime("%d/%m/%Y"),
                "amount": t.amount,
                "description": t.description,
            })

        self.categoriesView.displayCategoryDetail(
            name=category.name,
            allocated=category.allocatedAmount,
            spent=category.spentAmount(self.user.transactions),
            remaining=category.currentAmount(self.user.transactions),
            transactions=transactionData,
        )

    # --- transactions logic ---

    def refreshTransactions(self):
        categoryNames = [cat.name for cat in self.user.categories]
        self.transactionsView.updateCategoryDropdown(categoryNames)

        transactionData = []
        for t in self.user.transactions:
            transactionData.append({
                "category_name": t.category.name,
                "date": t.date.strftime("%d/%m/%Y"),
                "amount": t.amount,
                "description": t.description,
            })
        self.transactionsView.displayAllTransactions(transactionData)

    def addTransaction(self, data):
        """Called when user clicks Add Transaction on the transactions screen."""
        self._processTransaction(data, self.transactionsView)

    # --- shared helper ---

    def _processTransaction(self, data, view):
        """Validate input, create Transaction via model, update view."""
        # validate amount
        try:
            amount = float(data["amount"])
        except ValueError:
            view.showError("Amount must be a valid number.")
            return

        if amount == 0:
            view.showError("Amount cannot be zero.")
            return

        # make expenses negative
        if amount > 0:
            amount = -amount

        # find category
        category = self.user.findCategory(data["category_name"])
        if category is None:
            view.showError("Category not found.")
            return

        # create transaction via model (validates date + description)
        try:
            transaction = Transaction(category, data["date"], amount, data["description"])
            self.user.addTransaction(transaction)
        except ValueError as e:
            view.showError(str(e))
            return

        view.showSuccess("Transaction added successfully.")
        view.clearForm()

        # refresh whichever screen we're on
        if view == self.dashboardView:
            self.refreshDashboard()
        elif view == self.transactionsView:
            self.refreshTransactions()
