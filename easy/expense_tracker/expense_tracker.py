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
    
    print("\n#  Date         Category        Amount   Note")
    print("-- -----------  --------------- -------- --------------")
    for row, e in enumerate(data, start=1):
        date = e.get("date", "")
        category = e.get("category", "")
        amount = e.get("amount", 0)
        note = e.get("note", "")
        print(f"{row:<2} {date:<12} {category:<15} ${amount:<8.2f} {note}")

def add_expense():
    with DATAFILE.open("w") as file:
        json.dump()

if __name__ == "__main__":
    while True:
        user_option = prompt_option()
        if user_option == 1:
            view_expenses()
        elif user_option == 2:
            print('You chose option 2')
        elif user_option == 3:
            print('You chose option 3')
        elif user_option == 4:
            print('You chose option 4')
        elif user_option == 5:
            print('Exiting...')
            break