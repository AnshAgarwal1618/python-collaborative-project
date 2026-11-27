import csv
import os

# Task Dev - Team Workload Balancer

MEMBERS_FILE = "members.csv"
TASKS_FILE = "tasks.csv"

members = {} 
tasks = []    

def save_data():
    with open(MEMBERS_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "skill", "max_load", "load"])
        for name, d in members.items():
            w.writerow([name, d["skill"], d["max_load"], d["load"]])

    with open(TASKS_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "title", "hours", "skill", "assigned_to", "status"])
        for t in tasks:
            w.writerow([t["id"], t["title"], t["hours"], t["skill"], t["assigned_to"], t["status"]])

def load_data():
    members.clear()
    tasks.clear()
    if os.path.exists(MEMBERS_FILE):
        with open(MEMBERS_FILE, "r", newline="") as f:
            for r in csv.DictReader(f):
                members[r["name"]] = {
                    "skill": r["skill"],
                    "max_load": float(r["max_load"]),
                    "load": float(r["load"])
                }
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", newline="") as f:
            for r in csv.DictReader(f):
                tasks.append({
                    "id": int(r["id"]),
                    "title": r["title"],
                    "hours": float(r["hours"]),
                    "skill": r["skill"],
                    "assigned_to": r["assigned_to"],
                    "status": r["status"]
                })

def add_member():
    name = input("Member name: ").strip()
    if not name or name in members:
        print("Invalid or duplicate member name.")
        return

    skill = input("Primary skill (e.g. Coding, Design, Testing, Docs): ").strip().title()
    if not skill:
        print("Skill cannot be empty.")
        return

    try:
        max_load = float(input("Max workload capacity (hours): "))
        if max_load <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid positive number for hours.")
        return

    members[name] = {"skill": skill, "max_load": max_load, "load": 0.0}
    save_data()
    print(f"Added {name} ({skill}, max {max_load}h).")

def find_best_member(hours, req_skill):

    available = [
        name for name, d in members.items()
        if d["load"] + hours <= d["max_load"]
    ]
    if not available:
        return None, "Overload"

    matched = [
        name for name in available
        if members[name]["skill"].lower() == req_skill.lower()
    ]

    candidates = matched if matched else available
    reason = "Skill Match + Least Load" if matched else "Least Load (Fallback)"

    best = min(
        candidates,
        key=lambda n: (members[n]["load"], -(members[n]["max_load"] - members[n]["load"]))
    )
    return best, reason

def add_task():
    if not members:
        print("Add at least one team member first.")
        return

    title = input("Task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return

    req_skill = input("Required skill: ").strip().title()
    if not req_skill:
        print("Required skill cannot be empty.")
        return

    try:
        hours = float(input("Estimated hours: "))
        if hours <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid positive number for hours.")
        return

    chosen, reason = find_best_member(hours, req_skill)
    tid = len(tasks) + 1

    if chosen:
        members[chosen]["load"] += hours
        tasks.append({
            "id": tid, "title": title, "hours": hours,
            "skill": req_skill, "assigned_to": chosen, "status": "Assigned"
        })
        print(f"[ASSIGNED] Task #{tid} '{title}' ({hours}h) -> {chosen} ({reason})")
    else:
        tasks.append({
            "id": tid, "title": title, "hours": hours,
            "skill": req_skill, "assigned_to": "Unassigned", "status": "Backlog"
        })
        print(f"[OVERLOAD] No member has {hours}h free. Task #{tid} moved to Backlog.")

    save_data()

def view_summary():
    if not members:
        print("No team members added yet.")
        return

    print("\n--- TEAM WORKLOAD ---")
    print(f"{'Name':<16} {'Skill':<12} {'Load / Max':<14} {'Tasks'}")
    print("-" * 60)
    for name, d in members.items():
        m_tasks = [
            f"#{t['id']} {t['title']}"
            for t in tasks
            if t["assigned_to"] == name and t["status"] == "Assigned"
        ]
        load_str = f"{d['load']:.1f} / {d['max_load']:.1f}h"
        print(f"{name:<16} {d['skill']:<12} {load_str:<14} {', '.join(m_tasks) or 'None'}")

    loads = [d["load"] for d in members.values()]
    avg = sum(loads) / len(loads)
    print("-" * 60)
    print(f"Total Load: {sum(loads):.1f}h | Avg: {avg:.1f}h | Max-Min Gap: {max(loads) - min(loads):.1f}h")

    backlog = [t for t in tasks if t["status"] == "Backlog"]
    if backlog:
        print("\nBacklog (Unassigned Tasks):")
        for t in backlog:
            print(f"  #{t['id']} {t['title']} ({t['hours']}h, {t['skill']})")

def complete_task():
    active = [t for t in tasks if t["status"] == "Assigned"]
    if not active:
        print("No active assigned tasks.")
        return

    for t in active:
        print(f"#{t['id']} - {t['title']} ({t['hours']}h) -> {t['assigned_to']}")

    try:
        tid = int(input("Enter Task ID to mark completed: "))
    except ValueError:
        print("Invalid ID.")
        return

    for t in tasks:
        if t["id"] == tid and t["status"] == "Assigned":
            t["status"] = "Completed"
            owner = t["assigned_to"]
            if owner in members:
                members[owner]["load"] = max(0.0, members[owner]["load"] - t["hours"])
            save_data()
            print(f"Task #{tid} marked Completed. Freed {t['hours']}h for {owner}.")
            return
    print("Active task ID not found.")

def reset_data():
    confirm = input("Erase all members and tasks? (y/n): ").strip().lower()
    if confirm == "y":
        members.clear()
        tasks.clear()
        for f in (MEMBERS_FILE, TASKS_FILE):
            if os.path.exists(f):
                os.remove(f)
        print("All data cleared.")

def main():
    load_data()
    while True:
        print("\n=== TASK DEV: TEAM WORKLOAD BALANCER ===")
        print("1. Add Team Member")
        print("2. Add & Auto-Assign Task")
        print("3. View Workload Summary")
        print("4. Mark Task Completed")
        print("5. Reset All Data")
        print("6. Exit")

        ch = input("Choose (1-6): ").strip()
        if ch == "1":
            add_member()
        elif ch == "2":
            add_task()
        elif ch == "3":
            view_summary()
        elif ch == "4":
            complete_task()
        elif ch == "5":
            reset_data()
        elif ch == "6":
            print("Saved. Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 6.")

if __name__ == "__main__":
    main()