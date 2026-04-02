import os
import csv
from datetime import datetime

file="expense.csv" #file name for storing expenses, it will be created in the same directory as the script if it doesn't exist

def add_expense():
    date=input("Date(YYYY-MM-DD) or press Enter for today's date: ").strip()
    if not date:
        
        date = datetime.today().strftime("%Y-%m-%d") #if the user presses Enter without entering a date, the current date is used, strftime is used to format the date in the desired format
    category=input("Category(Food / transport / shopping/ others )").strip()
    while True:
        try:
            amount=float(input("Amount: "))
            break
        except ValueError:
            print("Enter a valid amount")
    note=input("Note (optional): ").strip()
    
    file_exists=os.path.exists(file)
    with open(file,"a",newline='') as csvfile:#open the csv file in append mode, newline='' is used to avoid adding extra blank lines in the csv file
        fieldname=['date','category','amount','note']#list of field names in the csv file, these should match the keys in the dictionary passed to writerow() method
        writer=csv.DictWriter(csvfile,fieldnames=fieldname)#writer object to write data in csv file, dictwriter is used to write data in dictionary format, csvfile is the file object, fieldnames is the list of field names in the csv file
        if not file_exists:
            writer.writeheader()  #write the header row in the csv file if the file is being created for the first time   
        writer.writerow({'date':date,'category':category,'amount':amount,'note':note}) #write a row of data in the csv file, the data is passed as a dictionary where the keys are the field names and the values are the corresponding values for that row
    print("Expense added successfully!")

def view_expenses():
    if not os.path.exists(file):
        print("No expenses found.")
        return
    with open(file,"r") as csvfile:
        reader=csv.DictReader(csvfile) #reader object to read data from csv file, dictreader is used to read data in dictionary format, csvfile is the file object
        print(f"{'Date':<12} {'Category':<15} {'Amount':<10} {'Note'}") #print the header row for displaying expenses, the <12, <15, <10 are used to left align the text and set the width of each column
        print("-"*50) #print a separator line
        for row in reader:
            print(f"{row['date']:<12} {row['category']:<15} {row['amount']:<10} {row['note']}") #print each row of expenses, the values are accessed using the keys of the dictionary   
    
def delete_expenses():
    if not os.path.exists(file):   
        print("No expenses found.")
        return
    expenses=[]
    with open(file,"r") as csvfile:
        reader=csv.DictReader(csvfile)
        for row in reader:
            expenses.append(row)
    count=1
    for row in expenses:
        print(f"{count}. {row['date']}, {row['category']}, {row['amount']}, {row['note']}") #print each expense with a number for selection, the values are accessed using the keys of the dictionary
        count +=1
        
    choice=int(input("Enter the number of the expense to delete: "))
    expenses.pop(choice-1) #remove the selected expense from the list, choice-1 is used because the list index starts from 0
           
    with open(file,"w",newline='') as csvfile:
        fieldname=['date','category','amount','note']
        writer=csv.DictWriter(csvfile,fieldnames=fieldname)
        writer.writeheader() #write the header row in the csv file
        for expense in expenses:
            writer.writerow(expense) #write each remaining expense back to the csv file
    print("Expense deleted successfully!")
    

def monthly_summary():
    if not os.path.exists(file):
        print("No expenses found.")
        return
    month = input("Enter the month and year (YYYY-MM): ")
    expenses = []
    with open(file, "r") as csvfile:
        reader = csv.DictReader(csvfile)   # ✅ indented inside with block
        for row in reader:                 # ✅ indented inside with block
            if row['date'].startswith(month):
                expenses.append(row)

    total = {}
    for row in expenses:
        category = row['category']
        amount = float(row['amount'])
        if category not in total:
            total[category] = 0
        total[category] += amount          # ✅ outside the if, inside the for

    grand_total = 0                        # ✅ outside all loops
    for category, amount in total.items():
        print(f"{category}: {amount}")
        grand_total += amount
    print(f"Total: ${grand_total:.2f}")
    show_chart(total)

def show_chart(total):
    import matplotlib.pyplot as plt
    categories=list(total.keys())
    amounts=list(total.values())
    
    plt.bar(categories, amounts)
    plt.xlabel('Categories')
    plt.ylabel('Amount')
    plt.title('Expense Distribution')
    plt.show()
def main():
    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Monthly Summary")
        print("5. Exit")
        
        choice=input("Enter your choice: ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            delete_expenses()
        elif choice == '4':
            monthly_summary()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
        main()
 
