"""
Project Studio: Task Summary and Progress Analyzer
Program 2 - Independent task data collection and reporting.
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_non_negative_integer(prompt):
    """Read a whole number that is zero or greater."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
            if value >= 0:
                return value
            print("Please enter zero or a positive whole number.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_non_empty_title():
    """Read a non-empty task title."""
    while True:
        title = input("Task title: ").strip()
        if title:
            return title
        print("Task title cannot be empty.")


def get_choice(options, label):
    """Read a valid category or status, ignoring letter case."""
    while True:
        print(f"Available {label.lower()}s: {', '.join(options)}")
        value = input(f"Task {label.lower()}: ").strip().title()
        if value in options:
            return value
        print(f"Invalid {label.lower()}. Please select one of the listed options.")


def collect_tasks():
    """Collect independent task records from the user."""
    number_of_tasks = get_non_negative_integer("How many tasks do you want to analyze? ")
    tasks = []

    for number in range(1, number_of_tasks + 1):
        print(f"\n--- Enter Task {number} ---")
        task = {
            "title": get_non_empty_title(),
            "category": get_choice(CATEGORIES, "Category"),
            "status": get_choice(STATUSES, "Status"),
        }
        tasks.append(task)

    return tasks


def generate_summary(tasks):
    """Calculate and return summary statistics and task groups."""
    total = len(tasks)
    completed_tasks = [task for task in tasks if task["status"] == "Completed"]
    pending_tasks = [task for task in tasks if task["status"] == "Pending"]
    category_counts = {
        category: sum(1 for task in tasks if task["category"] == category)
        for category in CATEGORIES
    }
    completion_percentage = (len(completed_tasks) / total * 100) if total else 0.0

    return {
        "total": total,
        "completed": len(completed_tasks),
        "pending": len(pending_tasks),
        "category_counts": category_counts,
        "completion_percentage": completion_percentage,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
    }


def display_task_list(title, tasks):
    """Display a named task group, including its empty state."""
    print(f"\n{title}:")
    if not tasks:
        print("  None")
        return
    for task in tasks:
        print(f"  - {task['title']} ({task['category']})")


def display_summary(tasks):
    """Print the complete progress report."""
    summary = generate_summary(tasks)
    print("\n========== TASK PROGRESS REPORT ==========")
    print(f"Total tasks: {summary['total']}")
    print(f"Completed tasks: {summary['completed']}")
    print(f"Pending tasks: {summary['pending']}")
    print("\nCategory-wise task counts:")
    for category, count in summary["category_counts"].items():
        print(f"  {category}: {count}")
    print(f"\nTask completion: {summary['completion_percentage']:.2f}%")
    display_task_list("Pending tasks", summary["pending_tasks"])
    display_task_list("Completed tasks", summary["completed_tasks"])
    print("==========================================")


def main():
    """Run the independent analyzer."""
    print("PROJECT STUDIO: TASK SUMMARY ANALYZER")
    tasks = collect_tasks()
    display_summary(tasks)


if __name__ == "__main__":
    main()
