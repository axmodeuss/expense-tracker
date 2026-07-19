# 💰 Expense Tracker CLI

A lightweight, efficient, and robust command-line interface (CLI) application built with **Python 3.14**, **SQLite**, and **uv** to help you manage your personal finances seamlessly right from your terminal.

![Python Version](https://img.shields.io/badge/python-3.14-blue.svg)
![Database](https://img.shields.io/badge/database-SQLite-green.svg)
![Package Manager](https://img.shields.io/badge/manager-uv-purple.svg)

---

## ✨ Features

- ➕ Add Expenses: Record new expenses with a description and amount.
- 🔄 Update Expenses: Easily modify existing expense records by ID.
- ❌ Delete Expenses: Remove unwanted records from your history.
- 📋 List All Expenses: View a beautifully structured table of all your spending.
- 📊 Financial Summary: Get instant insights with a total spending summary.
- 📅 Monthly Breakdown: Filter summaries by specific months of the current year.

---

## 🛠️ Technologies Used

- Language: Python 3.14
- Database: SQLite (Local persistent storage)
- Argument Parsing: argparse (Built-in Python module)
- Environment Manager: uv (Fast Python package installer and resolver)

---

## 🚀 Installation & Setup

1. Clone the repository:
   git clone git@github.com:axmodeuss/expense-tracker.git
   cd expense-tracker

2. Sync the environment (Using uv):
   uv sync

---

## 💡 Usage Examples

You can run the application directly using "uv run main.py" or by setting up an alias/executable named "expense-tracker".

### 1. Add a New Expense
uv run main.py add --description "Lunch" --amount 20
# Output: Expense added successfully (ID: 1)

uv run main.py add --description "Dinner" --amount 10
# Output: Expense added successfully (ID: 2)

### 2. List All Expenses
uv run main.py list

Expected Output:
ID   Date        Description   Amount
1    2026-07-19  Lunch         $20
2    2026-07-19  Dinner        $10

### 3. Update an Expense
uv run main.py update --id 1 --amount 25
# Output: Expense updated successfully

### 4. Delete an Expense
uv run main.py delete --id 2
# Output: Expense deleted successfully

### 5. View General Summary
uv run main.py summary

Expected Output:
Total expenses: $25

### 6. View Summary by Month
Provide the month number (1-12) to get the current year's monthly summary:
uv run main.py summary --month 7

Expected Output:
Total expenses for July: $25

---

## 🗄️ Database

The application uses an SQLite database to ensure your financial data is safely stored locally on your machine. 

- Data persistence requires no external server setup.
- Handled with built-in Python optimization to ensure fast query responses.

---

## 🚀 Roadmap / Upcoming Features

Want to take this project to the next level? Here are the features planned for future updates:
- [ ] 🏷️ Categories: Tag expenses (e.g., Food, Transport, Rent) and filter them.
- [ ] 📉 Monthly Budgets: Set spending limits and receive warnings when exceeded.
- [ ] 📤 Export Data: Export all expense reports directly to a .csv file.