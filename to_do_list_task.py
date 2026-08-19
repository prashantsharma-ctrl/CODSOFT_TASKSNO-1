import json
import os
from datetime import date, timedelta


# File used to save tasks
FILE = "my_tasks.json"

tasks = []


# --------------------------------
# LOAD TASKS
# --------------------------------
def load_tasks():
    global tasks

    if os.path.exists(FILE):

        try:
            with open(FILE, "r") as file:
                tasks = json.load(file)

        except:
            tasks = []

    else:
        tasks = []


# --------------------------------
# SAVE TASKS
# --------------------------------
def save_tasks():

    with open(FILE, "w") as file:
        json.dump(tasks, file, indent=4)


# --------------------------------
# STARTING DATE
# --------------------------------
def get_starting_date():

    print("\nStarting Date")
    print("1. Yesterday")
    print("2. Today")
    print("3. Tomorrow")
    print("4. Other Date")

    choice = input("Choose: ").strip()

    today = date.today()

    if choice == "1":
        return str(today - timedelta(days=1))

    elif choice == "2":
        return str(today)

    elif choice == "3":
        return str(today + timedelta(days=1))

    elif choice == "4":
        return input("Enter date (DD-MM-YYYY): ").strip()

    else:
        print("Invalid choice.")
        return "Not Set"


# --------------------------------
# ADD TASK
# --------------------------------
def add_task():

    print("\n========== ADD TASK ==========")

    title = input("Enter task: ").strip()

    if title == "":
        print("Task cannot be empty.")
        return

    print("\nPriority")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority_choice = input("Choose priority: ").strip()

    if priority_choice == "1":
        priority = "High"

    elif priority_choice == "2":
        priority = "Medium"

    elif priority_choice == "3":
        priority = "Low"

    else:
        print("Invalid choice. Medium selected.")
        priority = "Medium"

    start_date = get_starting_date()

    task = {
        "title": title,
        "priority": priority,
        "starting_date": start_date,
        "completed": False
    }

    tasks.append(task)

    save_tasks()

    print("\nTask added successfully!")


# --------------------------------
# VIEW TASKS
# --------------------------------
def view_tasks():

    print("\n========== YOUR TASKS ==========")

    if len(tasks) == 0:
        print("No tasks available.")
        return

    for number, task in enumerate(tasks, 1):

        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print("\n-------------------------------")
        print("Task Number   :", number)
        print("Task          :", task["title"])
        print("Priority      :", task["priority"])
        print("Starting Date :", task["starting_date"])
        print("Status        :", status)
        print("-------------------------------")


# --------------------------------
# UPDATE TASK
# --------------------------------
def update_task():

    if len(tasks) == 0:
        print("\nNo tasks available.")
        return

    view_tasks()

    try:

        number = int(input("\nEnter task number to update: "))

        if number < 1 or number > len(tasks):
            print("Invalid task number.")
            return

        task = tasks[number - 1]

        new_title = input(
            "Enter new task or press Enter to keep old: "
        ).strip()

        if new_title != "":
            task["title"] = new_title

        print("\nPriority")
        print("1. High")
        print("2. Medium")
        print("3. Low")
        print("4. Keep old")

        choice = input("Choose: ").strip()

        if choice == "1":
            task["priority"] = "High"

        elif choice == "2":
            task["priority"] = "Medium"

        elif choice == "3":
            task["priority"] = "Low"

        save_tasks()

        print("Task updated successfully!")

    except ValueError:

        print("Please enter a number.")


# --------------------------------
# DELETE TASK
# --------------------------------
def delete_task():

    if len(tasks) == 0:
        print("\nNo tasks available.")
        return

    view_tasks()

    try:

        number = int(input("\nEnter task number to delete: "))

        if 1 <= number <= len(tasks):

            deleted = tasks.pop(number - 1)

            save_tasks()

            print(
                "Task deleted:",
                deleted["title"]
            )

        else:

            print("Invalid task number.")

    except ValueError:

        print("Please enter a number.")


# --------------------------------
# COMPLETE TASK
# --------------------------------
def complete_task():

    if len(tasks) == 0:
        print("\nNo tasks available.")
        return

    view_tasks()

    try:

        number = int(
            input("\nEnter task number to complete: ")
        )

        if 1 <= number <= len(tasks):

            tasks[number - 1]["completed"] = True

            save_tasks()

            print("Task completed successfully!")

        else:

            print("Invalid task number.")

    except ValueError:

        print("Please enter a number.")


# --------------------------------
# SEARCH TASK
# --------------------------------
def search_task():

    if len(tasks) == 0:
        print("\nNo tasks available.")
        return

    keyword = input(
        "\nEnter task name to search: "
    ).strip().lower()

    found = False

    for task in tasks:

        if keyword in task["title"].lower():

            status = (
                "Completed"
                if task["completed"]
                else "Pending"
            )

            print("\n-------------------------------")
            print("Task          :", task["title"])
            print("Priority      :", task["priority"])
            print("Starting Date :", task["starting_date"])
            print("Status        :", status)
            print("-------------------------------")

            found = True

    if not found:

        print("No matching task found.")


# --------------------------------
# STATISTICS
# --------------------------------
def statistics():

    total = len(tasks)

    completed = 0

    for task in tasks:

        if task["completed"]:
            completed += 1

    pending = total - completed

    print("\n========== STATISTICS ==========")
    print("Total Tasks     :", total)
    print("Completed Tasks :", completed)
    print("Pending Tasks   :", pending)


# --------------------------------
# MAIN PROGRAM
# --------------------------------

load_tasks()

while True:

    print("\n================================")
    print("         TO-DO LIST APP")
    print("================================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Search Task")
    print("7. Statistics")
    print("8. Exit")
    print("================================")

    choice = input("Enter your choice: ").strip()

    if choice == "1":

        add_task()

    elif choice == "2":

        view_tasks()

    elif choice == "3":

        update_task()

    elif choice == "4":

        delete_task()

    elif choice == "5":

        complete_task()

    elif choice == "6":

        search_task()

    elif choice == "7":

        statistics()

    elif choice == "8":

        print("\nThank you for using To-Do List App!")
        break

    else:

        print("\nInvalid choice. Please enter 1-8.")
