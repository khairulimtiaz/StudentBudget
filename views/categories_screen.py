import customtkinter as ctk


class CategoriesView(ctk.CTkFrame):
    """Categories screen - shows list of categories, click one to see its transactions."""

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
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
            headerFrame, text="Categories",
            font=ctk.CTkFont(size=28, weight="bold")
        ).pack(side="left", padx=20)

        # scrollable list of category cards
        self.listFrame = ctk.CTkScrollableFrame(self)
        self.listFrame.pack(fill="both", expand=True, padx=20, pady=10)

        # detail panel (hidden by default)
        self.detailFrame = ctk.CTkFrame(self)
        self.detailLabel = ctk.CTkLabel(self.detailFrame, text="", justify="left")
        self.detailLabel.pack(anchor="w", padx=10, pady=5)
        self.detailBox = ctk.CTkTextbox(self.detailFrame, height=200)
        self.detailBox.pack(fill="both", expand=True, padx=10, pady=10)
        ctk.CTkButton(
            self.detailFrame, text="← Back to Categories",
            command=self.hideDetail
        ).pack(pady=10)

    def displayCategories(self, categories):
        """Show the list of categories. Each category is a dict with name, allocated, spent, remaining."""
        # clear old cards
        for widget in self.listFrame.winfo_children():
            widget.destroy()

        if not categories:
            ctk.CTkLabel(self.listFrame, text="No categories yet.").pack(pady=20)
            return

        for cat in categories:
            card = ctk.CTkFrame(self.listFrame)
            card.pack(fill="x", pady=5)

            ctk.CTkLabel(
                card, text=cat["name"],
                font=ctk.CTkFont(size=16, weight="bold")
            ).pack(anchor="w", padx=15, pady=(10, 2))

            ctk.CTkLabel(
                card,
                text=f"Allocated: £{cat['allocated']:.2f}   |   Spent: £{cat['spent']:.2f}   |   Remaining: £{cat['remaining']:.2f}",
                font=ctk.CTkFont(size=12)
            ).pack(anchor="w", padx=15, pady=(0, 5))

            ctk.CTkButton(
                card, text="View Transactions", width=140,
                command=lambda name=cat["name"]: self.controller.showCategoryDetail(name)
            ).pack(anchor="w", padx=15, pady=(0, 10))

    def displayCategoryDetail(self, name, allocated, spent, remaining, transactions):
        """Show detail view for a single category."""
        self.listFrame.pack_forget()
        self.detailFrame.pack(fill="both", expand=True, padx=20, pady=10)

        self.detailLabel.configure(
            text=f"{name}\nAllocated: £{allocated:.2f}   |   Spent: £{spent:.2f}   |   Remaining: £{remaining:.2f}"
        )

        self.detailBox.delete("1.0", "end")
        if not transactions:
            self.detailBox.insert("end", "No transactions recorded for this category.\n")
        else:
            for t in transactions:
                self.detailBox.insert("end", f"{t['date']}  £{t['amount']:.2f}  {t['description']}\n")

    def hideDetail(self):
        """Go back from detail view to category list."""
        self.detailFrame.pack_forget()
        self.listFrame.pack(fill="both", expand=True, padx=20, pady=10)