<p align="center"><img src="assets/task-manager-banner.svg" alt="Python CLI Task Manager banner" width="100%"></p>

# Project Studio: CLI Task Manager

A Python command-line project for creating, organizing, searching, and tracking daily tasks, plus independently analyzing task progress.

## Project Overview

This repository contains two separate, independently executable Python programs. The Task Manager maintains tasks during its running session, while the Summary Analyzer collects its own task information and produces a progress report. The analyzer does not depend on data from Program 1.

## Description of Both Programs

### 1. `task_manager.py` — CLI Task Manager

A menu-based application with these operations:

1. Add a task with a non-empty title and description, a unique numeric ID, one of four categories, and an initial `Pending` status.
2. Display all tasks with ID, title, description, category, and status.
3. Search by task ID or exact title (case-insensitive).
4. Change a task status to `Pending` or `Completed`.
5. Delete a task by ID.
6. Filter and display tasks by category.
7. Count total, pending, and completed tasks.
8. Exit the application.

Supported categories: `Study`, `Work`, `Personal`, `Health`. Supported statuses: `Pending`, `Completed`.

Tasks are held in memory for the current application session; they are not saved to a file.

### 2. `task_summary_analyzer.py` — Task Summary and Progress Analyzer

This independent program asks how many tasks to analyze, then collects each task's title, category, and status. It reports total, completed, and pending counts; counts by category; completion percentage; and separate pending/completed task lists. It handles zero tasks and retries invalid input.


## Application Workflow

<p align="center"><img src="assets/task-manager-workflow.svg" alt="Task manager workflow" width="100%"></p>

## Project Features

<p align="center"><img src="assets/task-manager-features.svg" alt="Task manager features" width="100%"></p>

## Python Concepts Used

- Variables and data types: strings, integers, lists, tuples, and dictionaries.
- Input/output: `input()` and `print()`.
- Conditions: `if`, `elif`, and `else`.
- Loops: `while`, `for`, and `range()`.
- Functions: reusable functions, parameters, and return values.
- Scope: local variables within functions and module-level fixed option tuples.
- String handling: `.strip()`, `.title()`, and `.casefold()`.
- Lists: `.append()`, `.remove()`, list filtering, and `len()`.
- Tuples: fixed category and status choices.
- Searching, filtering, counting, validation, exception handling, and f-strings.

## Project Structure

```text
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
└── assets/
    ├── task-manager-banner.svg
    ├── task-manager-workflow.svg
    ├── task-manager-features.svg
    └── task-manager-footer.svg
```

## Requirements

- Python 3.8 or newer
- No third-party packages are required.

## How to Run Both Programs

Open a terminal in the project folder.

### Program 1

```bash
python task_manager.py
```

On Windows, `py task_manager.py` can also be used.

### Program 2

```bash
python task_summary_analyzer.py
```

On Windows, `py task_summary_analyzer.py` can also be used.

Run either file independently. The two programs do not need to be started together.

## Sample Input and Output

### Program 1 — Example session

Example inputs: choose `1`, enter title `Prepare Python assignment`, description `Complete CLI project`, category `Study`; then choose `2`, `7`, and `8`.

Representative output:

```text
Task added successfully. Task ID: 1

--- All Tasks ---
ID: 1 | Title: Prepare Python assignment
Description: Complete CLI project
Category: Study | Status: Pending
-------------------------------------------------------

--- Task Counts ---
Total tasks: 1
Pending tasks: 1
Completed tasks: 0

Thank you for using Project Studio. Goodbye!
```

### Program 2 — Example session

Example inputs:

```text
How many tasks do you want to analyze? 2
Task title: Read Python chapter
Task category: Study
Task status: Completed
Task title: Finish project report
Task category: Work
Task status: Pending
```

Representative report:

```text
========== TASK PROGRESS REPORT ==========
Total tasks: 2
Completed tasks: 1
Pending tasks: 1

Category-wise task counts:
  Study: 1
  Work: 1
  Personal: 0
  Health: 0

Task completion: 50.00%

Pending tasks:
  - Finish project report (Work)

Completed tasks:
  - Read Python chapter (Study)
==========================================
```

## Input Validation

- Task titles and descriptions cannot be blank.
- Categories accept only Study, Work, Personal, or Health (case-insensitive).
- Statuses accept only Pending or Completed (case-insensitive).
- The analyzer accepts only a non-negative whole number for the task count.
- The Task Manager validates menu choices and task IDs and handles missing tasks without terminating unexpectedly.
- The analyzer reports a 0.00% completion rate when there are no tasks.

## Unit Cases & Test Cases with Test Results

The following results are from automated checks of the program logic and interactive command-line flows. Tests were executed with Python's built-in `unittest` framework and redirected console input.

| Program | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| Task Manager | Add valid task | Task created with unique ID and Pending status | As expected | PASS |
| Task Manager | Empty title | Prompt again; do not create invalid task | As expected | PASS |
| Task Manager | Empty description | Prompt again; do not create invalid task | As expected | PASS |
| Task Manager | Invalid category | Reject and prompt again | As expected | PASS |
| Task Manager | View empty list | Show no-tasks message | As expected | PASS |
| Task Manager | Search existing task | Show matching details | As expected | PASS |
| Task Manager | Search missing task | Show not-found message | As expected | PASS |
| Task Manager | Update status | Change status to Completed | As expected | PASS |
| Task Manager | Delete existing task | Remove task and confirm | As expected | PASS |
| Task Manager | Invalid menu option | Show error and continue | As expected | PASS |
| Task Manager | Exit | End application cleanly | As expected | PASS |
| Analyzer | Multiple valid tasks | Collect and summarize records | As expected | PASS |
| Analyzer | Zero tasks | Show zero counts and 0.00% | As expected | PASS |
| Analyzer | Empty title | Reject and prompt again | As expected | PASS |
| Analyzer | Invalid category/status | Reject and prompt again | As expected | PASS |
| Analyzer | All completed | Completion is 100.00% | As expected | PASS |
| Analyzer | All pending | Completion is 0.00% | As expected | PASS |
| Analyzer | Mixed statuses | Correct counts and percentage | As expected | PASS |
| Analyzer | Same category repeated | Correct category total | As expected | PASS |

## Author Details

- **Author:** Maria Shabbir
- **GitHub Username:** [Maria7-devloper](https://github.com/Maria7-devloper)
- **Repository:** [python-cli-task-manager](https://github.com/Maria7-devloper/python-cli-task-manager)
- **Email:** [mariashabbirdev@gmail.com](mailto:mariashabbirdev@gmail.com)

## GitHub Upload Instructions

If the repository has not yet been created:

1. Sign in to GitHub and create a **public** repository named `python-cli-task-manager`.
2. Do not initialize it with a README if you already have this project README locally.
3. Open a terminal in this project folder and run:

```bash
git init
git add task_manager.py task_summary_analyzer.py README.md
git commit -m "Complete Project Studio CLI Task Manager"
git branch -M main
git remote add origin https://github.com/Maria7-devloper/python-cli-task-manager.git
git push -u origin main
```

If the remote repository is already connected, use:

```bash
git add .
git commit -m "Update Project Studio task manager"
git push
```

If Git reports `Everything up-to-date`, there are no new committed changes to push. Check `git status`; if files are modified, run `git add .`, then `git commit`, then `git push`.

## LMS Submission Checklist

Submit these required items:

- Public repository URL: https://github.com/Maria7-devloper/python-cli-task-manager
- `task_manager.py`
- `task_summary_analyzer.py`
- `README.md`

The repository URL above is the intended URL; this project has not been uploaded to GitHub by this package creation.
\n\n<p align="center"><img src="assets/task-manager-footer.svg" alt="Project Studio closing graphic" width="100%"></p>\n