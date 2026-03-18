import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime


class TransactionsView(ctk.CTkFrame):
    """Transactions screen - add new transactions and view all transactions."""

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.amount_var = ctk.StringVar()
        self.category_var = ctk.StringVar()
        self.description_var = ctk.StringVar()
        self.date_var = ctk.StringVar(value=datetime.now().strftime("%d/%m/%Y"))

        self.buildUI()

    def buildUI(self):
        # header with back button
        headerFrame = ctk.CTkFrame(self)
        headerFrame.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(
            headerFrame, text="← Back to Dashboard", width=160,
            command=lambda: self.controller.showDashboardScreen()
        ).pack(side="left")

        ctk.CTkLabel(
            headerFrame, text="Transactions",
            font=ctk.CTkFont(size=28, weight="bold")
        ).pack(side="left", padx=20)

        # add transaction form
        ctk.CTkLabel(self, text="Add Transaction",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=20, pady=(10, 0))

        formFrame = ctk.CTkFrame(self)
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

        ctk.CTkButton(formFrame, text="Add Transaction",
                      command=self.onAddTransaction).pack(fill="x", padx=10, pady=15)

        # all transactions list
        ctk.CTkLabel(self, text="All Transactions",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=20)

        self.transactionsBox = ctk.CTkTextbox(self, height=250)
        self.transactionsBox.pack(fill="both", expand=True, padx=20, pady=10)

    def onAddTransaction(self):
        """Collect form data and pass to controller."""
        data = {
            "amount": self.amount_var.get().strip(),
            "category_name": self.category_var.get().strip(),
            "description": self.description_var.get().strip(),
            "date": self.date_var.get().strip(),
        }
        self.controller.addTransaction(data)

    def clearForm(self):
        self.amount_var.set("")
        self.description_var.set("")
        self.date_var.set(datetime.now().strftime("%d/%m/%Y"))

    def updateCategoryDropdown(self, categoryNames):
        if not categoryNames:
            categoryNames = ["No categories available"]
        self.categoryDropdown.configure(values=categoryNames)
        if self.category_var.get() == "":
            self.category_var.set(categoryNames[0])

    def displayAllTransactions(self, transactions):
        self.transactionsBox.delete("1.0", "end")
        if not transactions:
            self.transactionsBox.insert("end", "No transactions recorded.\n")
            return
        for i, t in enumerate(transactions, start=1):
            self.transactionsBox.insert("end", f"Transaction {i}\n")
            self.transactionsBox.insert("end", f"Category: {t['category_name']}\n")
            self.transactionsBox.insert("end", f"Date: {t['date']}\n")
            self.transactionsBox.insert("end", f"Amount: £{t['amount']:.2f}\n")
            self.transactionsBox.insert("end", f"Description: {t['description']}\n")
            self.transactionsBox.insert("end", "\n")

    def showSuccess(self, message):
        messagebox.showinfo("Success", message)

    def showError(self, message):
        messagebox.showerror("Error", message)