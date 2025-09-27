from collections import defaultdict

task_num = 1
todo_list = {}

def options() -> str:
    string = (
        'please choose from options 1 - 5:\n'
        '     1. View tasks\n'
        '     2. Add a task\n'
        '     3. Mark task as done\n'
        '     4. Delete a task\n'
        '     5. Exit\n'
    )
    user_input = int(input(string))
    return user_input

def view_todo() -> str:
    for key, value in todo_list.items():
        print(f'task {key}: ', value)
    

def add_todo():
    user_todo = input("Enter your task: ")
    todo_list[task_num] = user_todo
    
def mark_todo():
    try:
        user_task_num = int(input("Please select which task you have completed: \n"))
        todo_list[user_task_num] += ' [x]'
    except ValueError:
        print('please enter a valid integer')

def delete_todo():
    try:
        user_del_todo = int(input("Enter the task # you'd like remove: "))
        todo_list.pop(user_del_todo, None)
    except ValueError:
        print('please enter a valid integer')
    

while True:
    try:
        user_input = options()

        if user_input == 1:
            view_todo()
        if user_input == 2:
            add_todo()
            task_num += 1
        if user_input == 3:
            mark_todo()
        if user_input == 4:
            delete_todo()
            task_num -= 1
        if user_input == 5:
            print('Thank you for using the to do list!')
            task_num = 0
            break

    except ValueError or 1 > user_input > 5:
        print('Invalid input, please choose between 1 - 5')


