from modules.file_handler import load_data, save_data
from datetime import date

#load data once 
expense = load_data()
categories = [
            "Food",
            "Groceries",
            "Transportation",
            "Education",
            "Shopping",
            "Entertainment",
            "Health",
            "Fitness",
            "Bills & Utilities",
            "Personal Care",
            "Travel",
            "Social",
            "Electronics",
            "Family",
            "Other"
        ]

pay_method = ['upi', 'cash', 'card']

def add_expense():
    if expense:
        expense_id = max(item['id'] for item in expense) + 1
    else:
        expense_id = 1 #it will create id for each expense

    # get amount
    try:
        amount = float(input("Enter the amount: ").strip())

    except ValueError:
        print("Enter a Valid amount")
        return

    if amount <= 0:
        print("Amount should Greater than 0!!")
        return

    # get category
    category = input("Enter Category: ").strip().title()

    if category not in categories:
        print(f"Enter valid category from this {categories}")
        return

    # get Description
    description = input("Enter the description: ").strip()

    if not description:
        print("Please Enter valid description")
        return

    # get Date
    expense_date = date.today().isoformat()

    #get payment method
    payment_method = input('enter the payment method').strip().lower()

    if payment_method not in pay_method:
        print(f"Enter valid payment method from {pay_method}")
        return

    # Store expense
    expense.append({
        'id': expense_id,
        'amount': amount,
        'category': category,
        'description': description,
        'date': expense_date,
        'payment_method': payment_method
    })

    save_data(expense)
    print("Data Enter Succefully!")


def view_expense():

    if not expense:
        print("No expense found!")
        return

    for item in expense:
        display_item(item)

    print("-" * 35)

def search_by_id(expense_id):

    found = False

    if not expense:
        print("No expense found!")
        return

    for item in expense:

        if item['id'] == expense_id:
                
                found = True

                display_item(item)

                break

    if not found:
        print("Expense ID not found!")      


def update_expense(expense_id):

    if not expense:
        print("There are no expenses!")
        return

    categories = [
        "Food", "Groceries", "Transportation",
        "Education", "Shopping", "Entertainment",
        "Health", "Fitness", "Bills & Utilities",
        "Personal Care", "Travel", "Social",
        "Electronics", "Family", "Other"
    ]

    pay_method = ["upi", "cash", "card"]

    print("What do you want to update?")

    try:
        op = int(input("""
        1. Amount
        2. Category
        3. Description
        4. Payment method

        Enter choice: """))

    except ValueError:
        print("Please provide a valid option!")
        return

    for item in expense:

        if item['id'] == expense_id:

            if op == 1:

                try:
                    new_amount = float(input("Enter new amount: "))

                except ValueError:
                    print("Enter a valid amount!")
                    return

                if new_amount <= 0:
                    print("Amount must be greater than 0!")
                    return

                item['amount'] = new_amount
                print("Amount updated successfully!")

            elif op == 2:

                new_category = input("Enter new category: ").strip().title()

                if new_category not in categories:
                    print(f"Enter a valid category: {categories}")
                    return

                item['category'] = new_category
                print("Category updated successfully!")

            elif op == 3:

                new_description = input("Enter new description: ").strip()

                if not new_description:
                    print("Description cannot be empty!")
                    return

                item['description'] = new_description
                print("Description updated successfully!")

            elif op == 4:

                new_payment_method = input(
                    "Enter new payment method: "
                ).strip().lower()

                if new_payment_method not in pay_method:
                    print(f"Enter a valid method: {pay_method}")
                    return

                item['payment_method'] = new_payment_method
                print("Payment method updated successfully!")

            else:
                print("Invalid option!")
                return

            save_data(expense)
            print("Expense updated successfully!")
            
            return

    print("Expense ID not found!")


def display_item(item):

    print("-" * 35)
    print(f"Expense ID: {item['id']}")
    print(f"Amount: ₹{item['amount']}")
    print(f"Category: {item['category']}")
    print(f"Description: {item['description']}")
    print(f"Date: {item['date']}")
    print(f"Payment Method: {item['payment_method']}")



def delete_expense():

    found = False

    if not expense:
        print("Expense are Emplty")
        return

    try:
        expense_id = int(input("Enter the expense id: "))

    except ValueError:
        print("Enter a valid ID")
        return

    for item in expense:

        if item['id'] == expense_id:

            found = True

            expense.remove(item)
            print("Expense deleted successfully!")

            save_data(expense)

            break

    if not found:
        print("enter a valid id")
        return

