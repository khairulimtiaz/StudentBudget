import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime


class DashboardView(ctk.CTkFrame):
    """Dashboard screen - displays summary, categories, quick add, recent transactions."""

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.amount_var = ctk.StringVar()
        self.category_var = ctk.StringVar()
        self.description_var = ctk.StringVar()
        self.date_var = ctk.StringVar(value=datetime.now().strftime("%d/%m/%Y"))

        self.buildUI()

    def buildUI(self):
        # scrollable container for all content
        scrollFrame = ctk.CTkScrollableFrame(self)
        scrollFrame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(scrollFrame, text="Dashboard", font=ctk.CTkFont(size=28, weight="bold"))
        title.pack(pady=10)

        # navigation buttons
        buttonFrame = ctk.CTkFrame(scrollFrame)
        buttonFrame.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(
            buttonFrame, text="Categories Screen",
            command=lambda: self.controller.showCategoriesScreen()
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkButton(
            buttonFrame, text="Transactions Screen",
            command=lambda: self.controller.showTransactionsScreen()
        ).pack(side="left", padx=10, pady=10)

        # summary
        self.summaryLabel = ctk.CTkLabel(scrollFrame, text="", justify="left")
        self.summaryLabel.pack(anchor="w", padx=20, pady=10)

        # categories box
        ctk.CTkLabel(scrollFrame, text="Budget Categories",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=20)
        self.categoriesBox = ctk.CTkTextbox(scrollFrame, height=180)
        self.categoriesBox.pack(fill="x", padx=20, pady=10)

        # quick add expense form
        ctk.CTkLabel(scrollFrame, text="Quick Add Expense",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=20)

        formFrame = ctk.CTkFrame(scrollFrame)
        formFrame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(formFrame, text="Amount").pack(anchor="w", padx=10, pady=(10, 0))
        ctk.CTkEntry(formFrame, textvariable=self.amount_var).pack(fill="x", padx=10, pady=5)

        ctk.CTkLabel(formFrame, text="Category").pack(anchor="w", padx=10, pady=(10, 0))
        self.categoryDropdown = ctk.CTkComboBox(formFrame, variable=self.category_var, values=[])
        self.categoryDropdown.pack(fill="x", padx=10, pady=5)

        ctk.CTkLabel(formFrame, text="Description").pack(anchor="w", padx=10, pady=(10, 0))
        ctk.CTkEntry(formFrame, textvariable=self.description_var).pack(fill="x", padx=10, pady=5)

        ctk.CTkLabel(formFrame, text="Date (DD/MM/YYYY)").pack(anchor="w", padx=10, pady=(10, 0))
        ctk.CTkEntry(formFrame, textvariable=self.date_var).pack(fill="x", padx=10, pady=5)

        ctk.CTkButton(formFrame, text="Add Expense",
                      command=self.onAddExpense).pack(fill="x", padx=10, pady=15)

        # recent transactions
        ctk.CTkLabel(scrollFrame, text="Recent Transactions",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=20)
        self.transactionsBox = ctk.CTkTextbox(scrollFrame, height=180)
        self.transactionsBox.pack(fill="x", padx=20, pady=(10, 20))

    def onAddExpense(self):
        """Collect form data and pass to controller."""
        data = {
            "amount": self.amount_var.get().strip(),
            "category_name": self.category_var.get().strip(),
            "description": self.description_var.get().strip(),
            "date": self.date_var.get().strip(),
        }
        self.controller.addExpenseFromDashboard(data)

    def clearForm(self):
        self.amount_var.set("")
        self.description_var.set("")
        self.date_var.set(datetime.now().strftime("%d/%m/%Y"))

    # --- methods the controller calls to update the display ---

    def updateSummary(self, monthlyIncome, totalSpent, availableToBudget):
        text = (
            f"Available to Budget: £{availableToBudget:.2f}\n"
            f"Monthly Income: £{monthlyIncome:.2f}\n"
            f"Total Spent: £{totalSpent:.2f}"
        )
        self.summaryLabel.configure(text=text)

    def updateCategoryDropdown(self, categoryNames):
        if not categoryNames:
            categoryNames = ["No categories available"]
        self.categoryDropdown.configure(values=categoryNames)
        if self.category_var.get() == "":
            self.category_var.set(categoryNames[0])

    def updateCategoriesBox(self, categories):
        self.categoriesBox.delete("1.0", "end")
        if not categories:
            self.categoriesBox.insert("end", "No categories yet.\n")
            return
        for cat in categories:
            self.categoriesBox.insert("end", f"Category: {cat['name']}\n")
            self.categoriesBox.insert("end", f"Allocated: £{cat['allocated']:.2f}\n")
            self.categoriesBox.insert("end", f"Spent: £{cat['spent']:.2f}\n")
            self.categoriesBox.insert("end", f"Remaining: £{cat['remaining']:.2f}\n")
            self.categoriesBox.insert("end", "\n")

    def updateTransactionsBox(self, transactions):
        self.transactionsBox.delete("1.0", "end")
        if not transactions:
            self.transactionsBox.insert("end", "No transactions recorded yet.\n")
            return
        for t in transactions:
            self.transactionsBox.insert("end", f"Description: {t['description']}\n")
            self.transactionsBox.insert("end", f"Category: {t['category_name']}\n")
            self.transactionsBox.insert("end", f"Date: {t['date']}\n")
            self.transactionsBox.insert("end", f"Amount: £{t['amount']:.2f}\n")
            self.transactionsBox.insert("end", "\n")

    def showSuccess(self, message):
        messagebox.showinfo("Success", message)

    def showError(self, message):
        messagebox.showerror("Error", message)