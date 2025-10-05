from pathlib import Path
import json

DATAFILE = Path(__file__).with_name("expenses.json")

option_string = (
    "Please choose between these options:\n"
    " 1. View Expenses\n"
    " 2. Add a new expense\n"
    " 3. View total spent\n"
    " 4. View expenses by category\n"
    " 5. Exit\n"
    "Enter option (1-5): "
)

def prompt_option():
    while True:
        try:
            choice = int(input(option_string))
            if 1 <= choice <= 5:
                return choice
            print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def view_expenses():
    if not DATAFILE.exists():
        print("No expenses yet (file not found)")
        return
    
    try:
        with DATAFILE.open("r") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        print("Your expenses.json is empty or invalid JSON")
        return
    
    if not isinstance(data, list):
        print("No expenses yet.")
        return
    
    print("\n#  Date         Category        Amount    Note")
    print("-- ----------- --------------- --------- --------------")
    for row, e in enumerate(data, start=1):
        date = e.get("date", "")
        category = e.get("category", "")
        amount = e.get("amount", 0)
        note = e.get("note", "")
        print(f"{row:<2} {date:<12} {category:<15} ${amount:<8.2f} {note}")
    print()

def add_expense():
    #1) read the existing list (or use []) if empty or file not found
    with open(DATAFILE, "r") as file:
        try:
            data = json.load(file)
            if not isinstance(data, list):
                data = []
        except (json.JSONDecodeError, FileNotFoundError):
            data = []
    
    #2) append a new dict
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount_raw = input("Enter amount: ")
    note = input("Enter note (optional): ")

    new_expense ={
            "date": date,
            "category": category,
            "amount": float(amount_raw),
            "note": note
            }
    
    #4) write back with json.dump.
    data.append(new_expense)
    with open(DATAFILE, "w") as file:
        json.dump(data, file, indent=4)
    print("Expense added successfully.")

def total_spent():
    with open(DATAFILE, "r") as file:
        try:
            data = json.load(file)
            if not isinstance(data,list):
                print("No expenses yet.")
                return
        except (json.JSONDecodeError, FileNotFoundError):
            print("No expenses yet.")
            return
    
    total_expenses = sum(e.get("amount", 0) for e in data)
    print(f"Total spent: ${total_expenses:.2f}")

def expenses_by_category():
    with open(DATAFILE, "r") as file:
        try:
            data = json.load(file)
            if not isinstance(data, list):
                print("No expenses under this category.")
                return
        except (json.JSONDecodeError, FileNotFoundError):
                print("No expensese under this category.")
                return
    
    user_category = input("Please choose the category: ")
    needle = user_category.casefold()

    total = 0.0
    matches = 0
    for d in data:
        cat_text = str(d.get("category", "")).casefold()
        if needle in cat_text:
            try:
                total += float(d.get("amount", 0) or 0)
            except (TypeError, ValueError):
                pass
            matches += 1
    
    if matches == 0:
        cats = sorted({d.get("category", "") for d in data if d.get("category")})
        print(f'No matches for "{user_category}". Try one of: {", ".join(cats) or "(none)"}')
        return

    print(f'Total spent in "{user_category}": ${total:.2f}')

    
if __name__ == "__main__":
    while True:
        user_option = prompt_option()
        if user_option == 1:
            view_expenses()
        elif user_option == 2:
            add_expense()
        elif user_option == 3:
            total_spent()
        elif user_option == 4:
            expenses_by_category()
        elif user_option == 5:
            print('Exiting...')
            break