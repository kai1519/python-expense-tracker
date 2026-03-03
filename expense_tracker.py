from typing import List
from expense import Expense
import calendar
import datetime
def main():
    print(f"Running Expense Tracker!")
    expense_file_path = "expenses.csv"
    budget=10000

    # Get user input for expense 
    expense = get_user_expense()


    #Write their expense  to a file.
    save_expense_to_file(expense, expense_file_path)
    
    #Read file and summarize expenses.
    summarize_expenses(expense_file_path,budget)
    


def get_user_expense():
    print(f"Getting User Expense")    
    expense_name = input("Enter Expense Name: ")
    expense_amount = float(input("Enter Expense Amount: "))
    expense_categories = [
        "Food",
        "Home",
        "Work",
        "Fun",
        "Misc",     
    ] 

    while True:
          print("Select a Category:")
          for i, category_name in enumerate(expense_categories):
            print(f" { i + 1}. {category_name}")
          value_range = f"[1-{len(expense_categories)}]"
          selected_index = int(input(f"Enter a category number {value_range}: ")) - 1
          if selected_index in range(len(expense_categories)):
            selected_category =expense_categories[selected_index]
            new_expense = Expense(name=expense_name,category=selected_category,amount=expense_amount)
            return new_expense
          else:
            print("Invalid category. Please try again.")

          
            

               
def save_expense_to_file(expense: Expense,expense_file_path):
    print(f"Saving User Expense:{expense} to {expense_file_path}")   
    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")


   
def summarize_expenses(expense_file_path,budget):
    print(f"Summarizing User Expense")    
    expenses : List[Expense] =[]
    with open(expense_file_path, "r") as f:
        lines = f.readlines()
        for line in lines:
            expense_name, expense_category, expense_amount = line.strip().split(",")
            line_expense = Expense(
                name=expense_name,
                category=expense_category,
                amount=float(expense_amount),
                
            )
            expenses.append(line_expense)

    amount_by_category = {}
    for expense in expenses:
        key = expense.category 
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount
    print("Expense Summary by Category:")
    for key,amount in amount_by_category.items():        
        print(f"{key}: ${amount:.2f}")

    total_expense = sum(x.amount for x in expenses) 
    print(f"You've spent a total of ${total_expense:.2f} this month!")   
    remaining_budget = budget - total_expense
    print(f"You have ${remaining_budget:.2f} remaining in your budget.")
    #Get the current date
    now = datetime.datetime.now()

    #Get the number of days in the current month
    days_in_month = calendar.monthrange(now.year, now.month)[1]

    #Calculate the remaining days in the month in the current month
    remaining_days = days_in_month - now.day

    daily_budget = remaining_budget / remaining_days 
    print(f"Budget Per Day: ${daily_budget:.2f}")

if __name__ == "__main__":
    main() 

