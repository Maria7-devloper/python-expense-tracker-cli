"""
Project Studio: CLI Task Manager
Program 1 - Interactive task management application.
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_non_empty_input(prompt):
    """Return non-empty user input, retrying until valid."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def choose_category():
    """Ask for and return a valid task category."""
    while True:
        print("Categories:", ", ".join(CATEGORIES))
        choice = input("Select category: ").strip().title()
        if choice in CATEGORIES:
            return choice
        print("Invalid category. Choose Study, Work, Personal, or Health.")


def find_task(tasks, search_value):
    """Find a task by ID or case-insensitive title."""
    value = search_value.strip()
    for task in tasks:
        if str(task["id"]) == value or task["title"].casefold() == value.casefold():
            return task
    return None


def add_task(tasks, next_id):
    """Collect validated details and append a new task."""
    print("\n--- Add New Task ---")
    title = get_non_empty_input("Task title: ")
    description = get_non_empty_input("Task description: ")
    category = choose_category()
    task = {
        "id": next_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    print(f"Task added successfully. Task ID: {next_id}")
    return next_id + 1


def display_task(task):
    """Print one task in a consistent format."""
    print(f"ID: {task['id']} | Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Category: {task['category']} | Status: {task['status']}")
    print("-" * 55)


def view_all_tasks(tasks):
    """Display every task or an empty-list message."""
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        display_task(task)


def search_task(tasks):
    """Search for a task by ID or title."""
    print("\n--- Search Task ---")
    value = input("Enter task ID or exact title: ").strip()
    if not value:
        print("Search value cannot be empty.")
        return
    task = find_task(tasks, value)
    if task:
        display_task(task)
    else:
        print("Task not found.")


def update_task_status(tasks):
    """Update a task to Pending or Completed."""
    print("\n--- Update Task Status ---")
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Enter a numeric ID.")
        return
    task = find_task(tasks, raw_id)
    if not task:
        print("Task not found.")
        return

    while True:
        print("1. Pending\n2. Completed")
        choice = input("Select new status: ").strip()
        if choice == "1":
            task["status"] = "Pending"
            break
        if choice == "2":
            task["status"] = "Completed"
            break
        print("Invalid status selection. Choose 1 or 2.")
    print(f"Task {task['id']} status updated to {task['status']}.")


def delete_task(tasks):
    """Delete a task after confirming its ID."""
    print("\n--- Delete Task ---")
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Enter a numeric ID.")
        return
    task = find_task(tasks, raw_id)
    if not task:
        print("Task not found.")
        return
    tasks.remove(task)
    print(f"Task {raw_id} deleted successfully.")


def display_by_category(tasks):
    """Display tasks belonging to a selected category."""
    print("\n--- Tasks by Category ---")
    category = choose_category()
    matches = [task for task in tasks if task["category"] == category]
    if not matches:
        print(f"No tasks found in the {category} category.")
        return
    for task in matches:
        display_task(task)


def count_tasks(tasks):
    """Display total, pending, and completed task counts."""
    total = len(tasks)
    pending = sum(1 for task in tasks if task["status"] == "Pending")
    completed = sum(1 for task in tasks if task["status"] == "Completed")
    print("\n--- Task Counts ---")
    print(f"Total tasks: {total}")
    print(f"Pending tasks: {pending}")
    print(f"Completed tasks: {completed}")


def display_menu():
    """Display the application menu."""
    print("\n========== PROJECT STUDIO: TASK MANAGER ==========")
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")


def main():
    """Run the menu-driven application."""
    tasks = []
    next_id = 1
    actions = {
        "1": lambda: None,
        "2": lambda: view_all_tasks(tasks),
        "3": lambda: search_task(tasks),
        "4": lambda: update_task_status(tasks),
        "5": lambda: delete_task(tasks),
        "6": lambda: display_by_category(tasks),
        "7": lambda: count_tasks(tasks),
    }

    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            next_id = add_task(tasks, next_id)
        elif choice in actions:
            actions[choice]()
        elif choice == "8":
            print("Thank you for using Project Studio. Goodbye!")
            break
        else:
            print("Invalid menu option. Please choose a number from 1 to 8.")


if __name__ == "__main__":
    main()
