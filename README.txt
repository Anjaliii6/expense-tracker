README.md.
Project Title

Expense Recording System

Description

The Expense Recording System is a Python-based command-line application that helps users manage daily expenses efficiently. Users can record expenses, categorize spending, view summaries, and analyze their spending habits.

Functionalities
Add expenses
View all expenses
Generate expense summaries
Filter expenses by date
Visualize expenses using charts
Persistent storage using JSON files
Technologies Used
Python
JSON
Matplotlib
Data Structures Used
1. List

Used to store multiple expense records.

Example:

expenses = []
2. Dictionary

Each expense is stored as a dictionary.

Example:

{
    "amount": 500,
    "description": "Groceries",
    "category": "Food",
    "date": "2026-05-29"
}
Algorithms Used
Summation for total expense calculation
Dictionary accumulation for category-wise totals
Date filtering using datetime
How to Run the Program
Step 1: Install Python

Download Python from:

Python Official Website

Step 2: Install Matplotlib

Open terminal or command prompt:

pip install matplotlib
Step 3: Run the Program
python expense_tracker.py
Sample Input and Output
Sample Input
Enter amount spent: ₹250
Enter expense description: Lunch
Choose category number: 4
Sample Output
Expense added successfully!
Expense Summary Example
--- Expense Summary ---
Total Spending: ₹1250.00

Spending by Category:
Groceries: ₹500.00
Transportation: ₹300.00
Entertainment: ₹450.00
Error Handling Included
Invalid numeric inputs
Incorrect menu choices
File reading errors
Empty expense records
Possible Future Improvements
GUI version using Tkinter
Export reports to Excel/PDF
User login system
Budget tracking and alerts
Database integration using SQLite