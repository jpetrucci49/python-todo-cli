import csv
import os

todos = []
stop = False

DIVIDER = "-" * 40


def get_todos():
    global todos
    return todos


def print_menu():
    print(f"\n{DIVIDER}")
    print("  TODO LIST")
    print(DIVIDER)
    print("  1. Add one task")
    print("  2. Delete a task")
    print("  3. Print the current list of tasks")
    print("  4. Save todo's to todos.csv")
    print("  5. Load todo's from todos.csv")
    print("  6. Exit")
    print(DIVIDER)


def add_one_task(title):
    global todos
    todos.append(title)


def print_list():
    global todos
    print(f"\n{DIVIDER}")
    print("  YOUR TASKS")
    print(DIVIDER)

    if len(todos) == 0:
        print("  (no pending tasks)")
        print(DIVIDER)
        return

    for index, task in enumerate(todos):
        print(f"  [{index + 1}] {task}")

    print(DIVIDER)
    print(f"  Total: {len(todos)} task(s)")


def delete_task(number_to_delete):
    global todos
    if len(todos) == 0:
        print("\n  There are no tasks to delete.")
        return False

    try:
        position = int(number_to_delete)
    except (ValueError, TypeError):
        print("\n  Invalid task number. Please enter a number.")
        return False

    if position < 1 or position > len(todos):
        print(f"\n  Invalid task number. Choose a number between 1 and {len(todos)}.")
        return False

    removed = todos.pop(position - 1)
    print(f'\n  Deleted: "{removed}"')
    return True


def save_todos():
    global todos
    with open("todos.csv", "w", newline="") as file:
        writer = csv.writer(file)
        for todo in todos:
            writer.writerow([todo])


def load_todos():
    global todos
    if not os.path.exists("todos.csv"):
        print("\n  todos.csv not found. Save tasks first or check the file path.")
        return False

    todos = []
    with open("todos.csv", "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
            if row:
                todos.append(row[0])

    return True


if __name__ == "__main__":
    print(f"\n{DIVIDER}")
    print("  Welcome to Todo List CLI")
    print(DIVIDER)

    if os.path.exists("todos.csv"):
        load_todos()
        if len(todos) > 0:
            print(f"\n  Loaded {len(todos)} saved task(s) from todos.csv.")

    while stop == False:
        print_menu()
        response = input("\n  Choose an option: ").strip()

        if response == "6":
            save_todos()
            print(f"\n{DIVIDER}")
            print(f"  Saved {len(todos)} task(s) to todos.csv.")
            print("  TODOs saved. Goodbye!")
            print(f"{DIVIDER}\n")
            stop = True
        elif response == "3":
            print_list()
        elif response == "2":
            print_list()
            number_to_delete = input("\n  Task number to delete: ").strip()
            delete_task(number_to_delete)
        elif response == "1":
            title = input("\n  Task title: ").strip()
            if title:
                add_one_task(title)
                print(f'\n  Added: "{title}"')
            else:
                print("\n  Task title cannot be empty.")
        elif response == "4":
            save_todos()
            print(f"\n  Saved {len(todos)} task(s) to todos.csv.")
        elif response == "5":
            if load_todos():
                print(f"\n  Loaded {len(todos)} task(s) from todos.csv.")
        else:
            print("\n  Invalid option. Please enter a number from 1 to 6.")
