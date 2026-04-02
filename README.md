🧾 Expense Tracker with Charts
A command-line expense tracking app built with Python that saves your expenses permanently and visualises your spending with a bar chart.

🚀 Features

➕ Add Expense — Enter date, category, amount and note
👀 View Expenses — See all expenses in a clean formatted table
🗑️ Delete Expense — Remove an expense by selecting its number
📊 Monthly Summary — View total spending per category for any month
📈 Bar Chart — Visual breakdown of spending using matplotlib


🛠️ Concepts Used
ConceptWhereFile handling (CSV)Saving & reading expensescsv.DictWriter / DictReaderWriting & reading rows as dictionariesos.path.exists()Checking if file exists before readingdatetime moduleAuto-filling today's dateData grouping with dictionariesMonthly summary by categorymatplotlibBar chart visualisationException handlingValidating amount inputModular functionsEach feature is its own function

📦 Requirements
pip install matplotlib

▶️ How to Run
python expense_tracker.py

📸 Sample Output
Expense Tracker
1. Add Expense
2. View Expenses
3. Delete Expense
4. Monthly Summary
5. Exit

Date         Category        Amount     Note
--------------------------------------------------
2026-04-02   Food            50.0       Lunch
2026-04-02   Transport       15.0       Bus


"Built from scratch, one function at a time." 💪
