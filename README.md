# StudentBudget

A desktop budgeting app for students, built on envelope budgeting: each month you split your money into categories (rent, groceries, transport...) and spend only from each category's budget. Built in Python with CustomTkinter as a 4-person team project for UCL ENGF0034.

## Features

- Onboarding flow to set up income and categories
- Dashboard with summary cards and a progress bar per category
- Add expenses and refunds against a category, with the most recent first
- Add and delete categories, reallocate budget between them, and get a warning when a category is overspent
- Data saved locally between sessions

## Design

Model-view-controller:

- **Model** (`model.py`): `User`, `Category` and `Transaction`, holding all budgeting logic
- **Views** (`views/`): onboarding, dashboard, categories and transactions screens, sharing one navigation bar
- **Controllers** (`AppController.py`, `OnboardingController.py`): route user actions to the model and refresh the views
- **Persistence** (`saveData.py`): pickles the `User` object to a local file (git-ignored)

## Run

```
pip install customtkinter
python main.py
```

## Team

Khairul Imtiaz Hamdi (backend architecture, MVC restructure, repo and integration, categories), Pratik Harani, Cedric Xie and Chutong (Harry) Huang.
