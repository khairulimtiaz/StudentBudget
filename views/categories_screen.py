def displayCategoriesList(categories):
    print("\nEnter a category number to see its transactions")
    print("Enter 0 to go back")
    print()

    for i, cat in enumerate(categories, start=1):
        print(str(i) + ". " + cat["name"])

    print()
    choice = input("Your choice: ").strip()
    return choice


def displayCategoryDetail(name, allocated, spent, remaining, transactions):
    print("\n" + name + " - TRANSACTIONS")
    print("Allocated: £" + str(allocated))
    print("Spent:     £" + str(spent))
    print("Remaining: £" + str(remaining))
    print()

    if not transactions:
        print("No transactions recorded for this category.")
    else:
        for t in transactions:
            print(t["date"] + "  £" + str(t["amount"]) + "  " + t["description"])
    print()

    input("Press Enter to go back...")