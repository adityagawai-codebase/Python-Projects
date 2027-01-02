from file_handler import load_data

expenses = load_data()

def total_expense_report():
    total_expense = 0
    total_transactions = len(expenses)
    if not expenses:
        print("Expense is empty")
        return
    
    for item in expenses:

        total_expense += item['amount']

    avg_amount = total_expense / len(expenses)

    return f"Total Transaction: {total_transactions} \nTotal Amount Spent: {total_expense} \nAverage Expense: {avg_amount}"

def category_wise():
    cat_expenses = {}

    if not expenses:
        print("Expenses is empty")
        return

    for item in expenses:

        category = item['category']
        amount = item['amount']

        if category in cat_expenses:

            cat_expenses[category] = cat_expenses[category] + amount

        else:
            
            cat_expenses[category] = amount

    print("\n========== CATEGORY REPORT ==========\n")

    for category, amount in cat_expenses.items():
        print(f"{category:<20}: ₹{amount:.2f}")

    total_categories = len(cat_expenses)
    total_spent = sum(cat_expenses.values())

    print("\n-------------------------------------")
    print(f"Total Categories  : {total_categories}")
    print(f"Total Spent       : ₹{total_spent:.2f}")
    print("=====================================")


    

    



    
        