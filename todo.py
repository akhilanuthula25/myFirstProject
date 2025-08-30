# Simple To-Do List App

todo_list = {}

def add_task(task, priority):
    todo_list[task] = priority
    print(f"Added task: '{task}' with priority '{priority}'")

def remove_task(task):
    if task in todo_list:
        del todo_list[task]
        print(f"Removed task: '{task}'")
    else:
        print(f"Task '{task}' not found.")

def show_tasks():
    if not todo_list:
        print("Your to-do list is empty.")
    else:
        print("Your To-Do List:")
        for task, priority in todo_list.items():
            print(f" - {task} [{priority}]")

# Example usage
add_task("Buy groceries", "High")
add_task("Read a book", "Low")
show_tasks()
remove_task("Buy groceries")
show_tasks()