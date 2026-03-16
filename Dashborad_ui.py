import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

try:
    from model import User, Category, Transaction
except ImportError:
    class Transaction:
        def __init__(self, category, date, amount, description):
            self.category = category
            self.amount = amount
            self.description = description

            try:
                parsed_date = datetime.strptime(date, "%d/%m/%Y")
            except ValueError:
                raise ValueError("Date must be in DD/MM/YYYY format")

            if parsed_date > datetime.now():
                raise ValueError("Date cannot be in the future")

            self.date = parsed_date

            words = description.strip().split()
            if len(words) > 100:
                raise ValueError("Description cannot be more than 100 words")

    class Category:
        def __init__(self, name, allocatedAmount):
            self.name = name
            self.allocatedAmount = allocatedAmount

        def currentAmount(self, transactions):
            current = self.allocatedAmount
            for t in transactions:
                if t.category == self:
                    current += t.amount
            return current

    class User:
        def __init__(self):
            self.categories = []
            self.transactions = []
            self.monthly_income = 0


class DashboardApp(ctk.CTk):
    def __init__(self, user):
        super().__init__()

        self.user = user

        self.title("Dashboard")
        self.geometry("900x700")

        self.amount_var = ctk.StringVar()
        self.category_var = ctk.StringVar()
        self.description_var = ctk.StringVar()
        self.date_var = ctk.StringVar(value=datetime.now().strftime("%d/%m/%Y"))

        self.build_ui()
        self.refresh_dashboard()

    def build_ui(self):
        title = ctk.CTkLabel(self, text="Dashboard", font=ctk.CTkFont(size=28, weight="bold"))
        title.pack(pady=10)

        button_frame = ctk.CTkFrame(self)
        button_frame.pack(fill="x", padx=20, pady=10)

        categories_button = ctk.CTkButton(
            button_frame,
            text="Categories Screen",
            command=self.open_categories
        )
        categories_button.pack(side="left", padx=10, pady=10)

        transactions_button = ctk.CTkButton(
            button_frame,
            text="Transactions Screen",
            command=self.open_transactions
        )
        transactions_button.pack(side="left", padx=10, pady=10)

        self.summary_label = ctk.CTkLabel(self, text="", justify="left")
        self.summary_label.pack(anchor="w", padx=20, pady=10)

        categories_title = ctk.CTkLabel(self, text="Budget Categories", font=ctk.CTkFont(size=20, weight="bold"))
        categories_title.pack(anchor="w", padx=20)

        self.categories_box = ctk.CTkTextbox(self, height=180)
        self.categories_box.pack(fill="x", padx=20, pady=10)

        quick_add_title = ctk.CTkLabel(self, text="Quick Add Expense", font=ctk.CTkFont(size=20, weight="bold"))
        quick_add_title.pack(anchor="w", padx=20)

        form_frame = ctk.CTkFrame(self)
        form_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(form_frame, text="Amount").pack(anchor="w", padx=10, pady=(10, 0))
        ctk.CTkEntry(form_frame, textvariable=self.amount_var).pack(fill="x", padx=10, pady=5)

        ctk.CTkLabel(form_frame, text="Category").pack(anchor="w", padx=10, pady=(10, 0))
        self.category_dropdown = ctk.CTkComboBox(form_frame, variable=self.category_var, values=[])
        self.category_dropdown.pack(fill="x", padx=10, pady=5)

        ctk.CTkLabel(form_frame, text="Description").pack(anchor="w", padx=10, pady=(10, 0))
        ctk.CTkEntry(form_frame, textvariable=self.description_var).pack(fill="x", padx=10, pady=5)

        ctk.CTkLabel(form_frame, text="Date (DD/MM/YYYY)").pack(anchor="w", padx=10, pady=(10, 0))
        ctk.CTkEntry(form_frame, textvariable=self.date_var).pack(fill="x", padx=10, pady=5)

        ctk.CTkButton(form_frame, text="Add Expense", command=self.add_expense).pack(fill="x", padx=10, pady=15)

        transactions_title = ctk.CTkLabel(self, text="Recent Transactions", font=ctk.CTkFont(size=20, weight="bold"))
        transactions_title.pack(anchor="w", padx=20)

        self.transactions_box = ctk.CTkTextbox(self, height=180)
        self.transactions_box.pack(fill="both", expand=True, padx=20, pady=10)

    def refresh_dashboard(self):
        self.update_summary()
        self.update_dropdown()
        self.update_categories_box()
        self.update_transactions_box()

    def update_summary(self):
        monthly_income = self.user.monthly_income

        total_spent = 0
        for transaction in self.user.transactions:
            if transaction.amount < 0:
                total_spent += abs(transaction.amount)

        total_allocated = 0
        for category in self.user.categories:
            total_allocated += category.allocatedAmount

        available_to_budget = monthly_income - total_allocated

        text = (
            f"Available to Budget: £{available_to_budget:.2f}\n"
            f"Monthly Income: £{monthly_income:.2f}\n"
            f"Total Spent: £{total_spent:.2f}"
        )

        self.summary_label.configure(text=text)

    def update_dropdown(self):
        names = []
        for category in self.user.categories:
            names.append(category.name)

        if len(names) == 0:
            names = ["No categories available"]

        self.category_dropdown.configure(values=names)

        if self.category_var.get() == "":
            self.category_var.set(names[0])

    def update_categories_box(self):
        self.categories_box.delete("1.0", "end")

        if len(self.user.categories) == 0:
            self.categories_box.insert("end", "No categories yet.\n")
            return

        for category in self.user.categories:
            spent = 0
            for transaction in self.user.transactions:
                if transaction.category == category and transaction.amount < 0:
                    spent += abs(transaction.amount)

            remaining = category.currentAmount(self.user.transactions)

            self.categories_box.insert("end", f"Category: {category.name}\n")
            self.categories_box.insert("end", f"Allocated: £{category.allocatedAmount:.2f}\n")
            self.categories_box.insert("end", f"Spent: £{spent:.2f}\n")
            self.categories_box.insert("end", f"Remaining: £{remaining:.2f}\n")
            self.categories_box.insert("end", "\n")

    def update_transactions_box(self):
        self.transactions_box.delete("1.0", "end")

        if len(self.user.transactions) == 0:
            self.transactions_box.insert("end", "No transactions recorded yet.\n")
            return

        sorted_transactions = sorted(self.user.transactions, key=lambda t: t.date, reverse=True)

        count = 0
        for transaction in sorted_transactions:
            if count == 5:
                break

            self.transactions_box.insert("end", f"Description: {transaction.description}\n")
            self.transactions_box.insert("end", f"Category: {transaction.category.name}\n")
            self.transactions_box.insert("end", f"Date: {transaction.date.strftime('%d/%m/%Y')}\n")
            self.transactions_box.insert("end", f"Amount: £{transaction.amount:.2f}\n")
            self.transactions_box.insert("end", "\n")

            count += 1

    def find_category(self, name):
        for category in self.user.categories:
            if category.name.lower() == name.lower():
                return category
        return None

    def add_expense(self):
        if len(self.user.categories) == 0:
            messagebox.showerror("Error", "No categories available.")
            return

        amount_text = self.amount_var.get().strip()
        category_name = self.category_var.get().strip()
        description = self.description_var.get().strip()
        date_text = self.date_var.get().strip()

        category = self.find_category(category_name)
        if category is None:
            messagebox.showerror("Error", "Category not found.")
            return

        try:
            amount = float(amount_text)
        except ValueError:
            messagebox.showerror("Error", "Amount must be a valid number.")
            return

        if amount == 0:
            messagebox.showerror("Error", "Amount cannot be zero.")
            return

        if amount > 0:
            amount = -amount

        try:
            new_transaction = Transaction(category, date_text, amount, description)
            self.user.transactions.append(new_transaction)
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return

        messagebox.showinfo("Success", "Expense added successfully.")

        self.amount_var.set("")
        self.description_var.set("")
        self.date_var.set(datetime.now().strftime("%d/%m/%Y"))

        self.refresh_dashboard()

    def open_categories(self):
        messagebox.showinfo("Info", "Categories screen not connected yet.")

    def open_transactions(self):
        messagebox.showinfo("Info", "Transactions screen not connected yet.")

# test data
def create_demo_user():
    user = User()
    user.monthly_income = 1200

    rent = Category("Rent", 500)
    groceries = Category("Groceries", 200)
    travel = Category("Travel", 80)
    entertainment = Category("Entertainment", 100)

    user.categories.append(rent)
    user.categories.append(groceries)
    user.categories.append(travel)
    user.categories.append(entertainment)

    user.transactions.append(Transaction(rent, "01/02/2025", -500, "Monthly rent"))
    user.transactions.append(Transaction(groceries, "11/02/2025", -12.40, "Tesco Express"))
    user.transactions.append(Transaction(travel, "10/02/2025", -20.00, "Oyster top-up"))
    user.transactions.append(Transaction(entertainment, "08/02/2025", -12.00, "Cinema"))

    return user


if __name__ == "__main__":
    demo_user = create_demo_user()
    app = DashboardApp(demo_user)
    app.mainloop()
