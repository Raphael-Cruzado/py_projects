✅ Personal To-Do List (CLI App)

A simple command-line tool to keep track of your tasks.
You can add, view, mark as done, and delete tasks — all from your terminal.
📝 How the App Works

    Show Menu

    1. View tasks
    2. Add a task
    3. Mark task as done
    4. Delete a task
    5. Exit

    User Chooses an Option

        1 → View tasks

            Shows all tasks with numbers (and ✅ if completed)

        2 → Add a task

            Asks: “What is your task?” and saves it

        3 → Mark task as done

            Asks for the task number and marks it as ✅

        4 → Delete a task

            Asks for the task number and removes it from the list

        5 → Exit

            Saves all changes and closes the program

    Data Storage

        All tasks are saved in a tasks.txt or tasks.json file

        Tasks remain even after you close the program

    Repeat Until Exit

        After each action, the menu is shown again until the user chooses to exit

💡 Optional Features

    Search tasks by keyword

    Due dates for tasks

    Sorting tasks by date or completion

    Colorful output for better readability

-----------------------------------------------------------------------------------------

⚡ Suggestions to Improve

1) Global task_num handling

Right now, deleting a task decreases task_num. This can cause numbering issues if you delete something in the middle.

Instead, just let tasks keep their ID (don’t decrement task_num).

Or, you could re-index tasks after a delete.

2) Marking tasks as done

Currently it appends [x] to the string, which means multiple [x] could pile up if someone marks it twice.

Improvement: store each task as a dictionary, e.g.:

-- todo_list[task_num] = {"task": user_todo, "done": False}

then when markind done:
-- todo_list[user_task_num]["done"] = True

And when printing:
-- status = "✅" if task["done"] else "❌"
-- print(f"Task {key}: {task['task']} {status}")


