import os

FILENAME = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        return [line.strip() for line in f.readlines()]

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def to_do_list():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do List Manager ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark Task Completed")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            new_task = input("Enter new task: ")
            tasks.append(new_task)
            save_tasks(tasks)
        elif choice == "3":
            show_tasks(tasks)
            try:
                task_num = int(input("Enter task number to delete: "))
                tasks.pop(task_num - 1)
                save_tasks(tasks)
            except (ValueError, IndexError):
                print("Invalid task number!")
        elif choice == "4":
            show_tasks(tasks)
            try:
                task_num = int(input("Enter task number to mark completed: "))
                tasks[task_num - 1] += " (Completed)"
                save_tasks(tasks)
            except (ValueError, IndexError):
                print("Invalid task number!")
        elif choice == "5":
            print("Exiting To-Do List Manager...")
            break
        else:
            print("Invalid choice!")

to_do_list()