import json

FILE = "tasks.json"


def load():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def find(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def add(tasks):
    title = input("Task title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    new_id = max([t["id"] for t in tasks], default=0) + 1
    tasks.append({"id": new_id, "title": title, "completed": False})
    save(tasks)
    print("Task added.")


def view(tasks):
    if not tasks:
        print("No tasks.")
        return

    for t in tasks:
        status = "Done" if t["completed"] else "Pending"
        print(f'{t["id"]}. {t["title"]} - {status}')


def get_id():
    try:
        return int(input("Task ID: "))
    except ValueError:
        print("Invalid ID.")
        return None


def update(tasks):
    task_id = get_id()
    if task_id is None:
        return

    task = find(tasks, task_id)

    if not task:
        print("Task not found.")
        return

    title = input("New title: ").strip()

    if title:
        task["title"] = title
        save(tasks)
        print("Task updated.")
    else:
        print("Title cannot be empty.")


def delete(tasks):
    task_id = get_id()
    if task_id is None:
        return

    task = find(tasks, task_id)

    if not task:
        print("Task not found.")
        return

    tasks.remove(task)
    save(tasks)
    print("Task deleted.")


def complete(tasks):
    task_id = get_id()
    if task_id is None:
        return

    task = find(tasks, task_id)

    if not task:
        print("Task not found.")
        return

    task["completed"] = True
    save(tasks)
    print("Task completed.")


def main():
    tasks = load()

    while True:
        print("\n1.Add  2.View  3.Update  4.Delete  5.Complete  6.Exit")
        choice = input("Choose: ")

        if choice == "1":
            add(tasks)
        elif choice == "2":
            view(tasks)
        elif choice == "3":
            update(tasks)
        elif choice == "4":
            delete(tasks)
        elif choice == "5":
            complete(tasks)
        elif choice == "6":
            break
        else:
            print("Invalid choice.")


main()