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