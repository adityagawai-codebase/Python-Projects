
from modules.expense_manager import (
    add_expense,
    view_expense, 
    search_by_id,
    update_expense,
    delete_expense
)

def main():
    print("Welcome to Personal Expense Tracker!!")
    print("=" * 40)

    while True:

        print("""
        1. Add Expense
        2. View all Expense
        3. Search Expense
        4. Expense Summary
        5. Delete Expense
        6. Exit""")

        try:
            option = int(input("Enter What you what to do: "))

        except ValueError:
            print('Please enter a Valid value!!')
            continue


        if (option == 1):
            add_expense()

        elif (option == 2):
            view_expense()

        elif (option == 3):
            expense_id = int(input("Enter the Expense id: "))
            search_by_id(expense_id)

        elif (option == 4):
            expense_id = int(input("Enter the Expense id: "))
            update_expense(expense_id)

        elif (option == 5):
            delete_expense()

        elif(option == 6):
            print("Thank you for using Personal Expense Tracker!")
            break

        else:
            print("Please enter a valid option!!")


if __name__ == "__main__":

    main()

