import json

FILE_NAME = "tasks.json"


def display_menu():
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Exit")


def load_tasks(filename=FILE_NAME):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Warning: tasks.json is invalid.")
        return []


def save_tasks(tasks, filename=FILE_NAME):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None


def get_next_id(tasks):
    if not tasks:
        return 1

    return max(task["id"] for task in tasks) + 1


def add_task(tasks):
    title = input("Enter task title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    task = {
        "id": get_next_id(tasks),
        "title": title,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully.")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\n===== TASKS =====")

    for task in tasks:
        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(
            f'ID: {task["id"]} | '
            f'Title: {task["title"]} | '
            f'Status: {status}'
        )


def update_task(tasks):
    try:
        task_id = int(input("Enter task ID: "))

    except ValueError:
        print("Please enter a valid number.")
        return

    task = find_task(tasks, task_id)

    if task is None:
        print("No task with that ID.")
        return

    new_title = input("Enter new task title: ").strip()

    if not new_title:
        print("Title cannot be empty.")
        return

    task["title"] = new_title

    save_tasks(tasks)

    print("Task updated successfully.")


def delete_task(tasks):
    try:
        task_id = int(input("Enter task ID: "))

    except ValueError:
        print("Please enter a valid number.")
        return

    task = find_task(tasks, task_id)

    if task is None:
        print("No task with that ID.")
        return

    tasks.remove(task)
    save_tasks(tasks)

    print("Task deleted successfully.")


def complete_task(tasks):
    try:
        task_id = int(input("Enter task ID: "))

    except ValueError:
        print("Please enter a valid number.")
        return

    task = find_task(tasks, task_id)

    if task is None:
        print("No task with that ID.")
        return

    if task["completed"]:
        print("Task is already completed.")
        return

    task["completed"] = True

    save_tasks(tasks)

    print("Task marked as completed.")


def main():
    tasks = load_tasks()

    running = True

    while running:

        display_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            update_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            complete_task(tasks)

        elif choice == "6":
            print("Goodbye!")
            running = False

        else:
            print("Invalid option. Please choose from 1 to 6.")


if __name__ == "__main__":
    main()