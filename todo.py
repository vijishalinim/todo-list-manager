import json
from datetime import datetime, timedelta

TASK_FILE = "tasks.json"

# -------------------- FILE HANDLING --------------------

def load_tasks():
    """Load tasks from file"""
    try:
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    """Save tasks to file"""
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


# -------------------- CORE FEATURES --------------------

def add_task(tasks):
    description = input("Enter task description: ").strip()
    due_date = input("Enter due date (YYYY-MM-DD) or press Enter to skip: ").strip()

    # validate date
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format! Task not added.")
            return

    task = {
        "description": description,
        "due_date": due_date,
        "status": "pending"
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks, filter_type="all"):
    print("\n---- TASK LIST ----")

    if filter_type == "completed":
        filtered = [t for t in tasks if t["status"] == "completed"]
    elif filter_type == "pending":
        filtered = [t for t in tasks if t["status"] == "pending"]
    elif filter_type == "due_soon":
        filtered = []
        today = datetime.now()
        for t in tasks:
            if t["due_date"]:
                due_date = datetime.strptime(t["due_date"], "%Y-%m-%d")
                if 0 <= (due_date - today).days <= 3:
                    filtered.append(t)
    else:
        filtered = tasks

    if not filtered:
        print("No tasks found.")
    else:
        for i, task in enumerate(filtered, 1):
            print(f"{i}. {task['description']} | Due: {task['due_date']} | Status: {task['status']}")

    print("--------------------\n")


def mark_complete(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to mark completed: "))
        tasks[num - 1]["status"] = "completed"
        save_tasks(tasks)
        print("Task marked as completed!")
    except:
        print("Invalid number!")


def edit_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to edit: "))
        task = tasks[num - 1]

        new_desc = input("New description (leave empty to keep same): ")
        new_due = input("New due date YYYY-MM-DD (leave empty to keep same): ")

        if new_desc:
            task["description"] = new_desc

        if new_due:
            try:
                datetime.strptime(new_due, "%Y-%m-%d")
                task["due_date"] = new_due
            except ValueError:
                print("Invalid date! Not updated.")

        save_tasks(tasks)
        print("Task updated!")

    except:
        print("Invalid selection!")


def delete_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to delete: "))
        tasks.pop(num - 1)
        save_tasks(tasks)
        print("Task deleted!")
    except:
        print("Invalid number!")


# -------------------- MENU SYSTEM --------------------

def menu():
    tasks = load_tasks()

    while True:
        print("""
========= TO-DO LIST MANAGER =========
1. Add Task
2. View All Tasks
3. View Completed Tasks
4. View Pending Tasks
5. View Tasks Due Soon (within 3 days)
6. Mark Task as Completed
7. Edit Task
8. Delete Task
9. Exit
======================================
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            view_tasks(tasks, "completed")
        elif choice == "4":
            view_tasks(tasks, "pending")
        elif choice == "5":
            view_tasks(tasks, "due_soon")
        elif choice == "6":
            mark_complete(tasks)
        elif choice == "7":
            edit_task(tasks)
        elif choice == "8":
            delete_task(tasks)
        elif choice == "9":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.")


# -------------------- RUN PROGRAM ------------------

if __name__ == "__main__":
    menu()
