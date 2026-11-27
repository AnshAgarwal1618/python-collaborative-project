# Task Div — Team Workload Balancer

A simple, menu-driven Python application that fairly distributes tasks across team members based on their **skills**, **current workload**, and **maximum capacity**. Built as a collaborative mini-project for **Computational Thinking and Programming (2026CSAE100)** at **Bennett University** (Academic Year 2026–27).

---

## Problem Statement

In college group projects and team assignments, tasks are often divided informally without tracking how much work each member already has or what skills they bring. As a result, a few active members get overloaded while others remain underutilized.

**Task Div** solves this by automating task assignment using a clear, unbiased algorithm so no member is overloaded and nobody is left idle.

---

## Features

1. **Add Team Member** — Register teammates with their name, primary skill (e.g., `Coding`, `Design`, `Testing`, `Docs`), and maximum capacity in hours.
2. **Add & Auto-Assign Task** — Automatically assigns incoming tasks using a skill- and load-based allocation algorithm, or places them in a **Backlog** if everyone is at capacity.
3. **View Workload Summary** — Displays a formatted table of every member's skill, current load vs. max capacity, assigned tasks, overall team stats (**Total Load**, **Average**, **Max–Min Gap**), and any unassigned Backlog tasks.
4. **Mark Task Completed** — Marks an active task as `Completed` and frees those hours from the member's active workload.
5. **Reset All Data** — Clears all in-memory records and deletes the CSV files after confirmation.
6. **Automatic CSV Persistence** — Saves and reloads all member and task data automatically using `members.csv` and `tasks.csv`.

---

## How the Allocation Algorithm Works

Whenever a new task is added, `find_best_member()` runs a three-step greedy algorithm:

1. **Capacity Filter (Overload Prevention):** Filters only members who can fit the task without crossing their limit (`current_load + task_hours <= max_load`). If no one has enough free hours, the task is moved to the **Backlog**.
2. **Skill Matching with Fallback:** Checks if any available member matches the task's required skill (case-insensitive). If yes, it narrows the selection to those members; otherwise, it falls back to all available members so work does not stall.
3. **Least-Load Selection & Tie-Breaker:** Picks the candidate with the lowest current workload. If two candidates have the same load, the tie-breaker chooses whoever has more remaining capacity.

---

## Tech Stack

- **Language:** Python 3
- **Standard Libraries Used:** `csv`, `os` (no external dependencies or `pip install` required)
- **Data Storage:** Local CSV files (`members.csv`, `tasks.csv`)

---

## Project Structure

```text
Python_collaborative_project/
├── task_div.py        # Main Python program
├── members.csv        # Auto-generated team member records
├── tasks.csv          # Auto-generated task and assignment records
└── README.md          # Project documentation
```

---

## How to Run

1. Clone the repository or download the project folder:
   ```bash
   git clone <your-repository-url>
   cd Python_collaborative_project
   ```
2. Run the program in your terminal:
   ```bash
   python task_div.py
   ```
3. Use the interactive menu (`1`–`6`) to add members, assign tasks, view workload summaries, mark tasks completed, or reset data.

---

## Sample Menu Output

```text
=== TASK DIV: TEAM WORKLOAD BALANCER ===
1. Add Team Member
2. Add & Auto-Assign Task
3. View Workload Summary
4. Mark Task Completed
5. Reset All Data
6. Exit
```

---

## Team Members & Contributions

| Student Name | Enrollment No. | Batch | Contribution |
| :--- | :--- | :--- | :--- |
| **Daksh Soni (Leader)** | S26CSEU0293 | Batch 9 | Coded the main program |
| **Ansh Agarwal** | S26CSEU0328 | Batch 10 | Coded the main program |
| **Lakshay Jeet Singh** | S26CSEU0324 | Batch 10 | Proposed the project idea and prepared the project report |
| **Krishna Garg** | S26CSEU0335 | Batch 10 | Tested and debugged the code |
| **Sanyam Khatri** | S26CSEU0296 | Batch 9 | Prepared the project report |

---

## Future Improvements

- Support multiple skills per member and task deadlines/priorities.
- Automatically assign waiting Backlog tasks whenever an active task is marked completed.
- Add a simple graphical or web interface for remote teams.