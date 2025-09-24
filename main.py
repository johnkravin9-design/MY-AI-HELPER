#!/usr/bin/env python3
import sys
import json
from pathlib import Path

DATA_FILE = Path.home() / ".my_ai_helper_tasks.json"

def load_tasks():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(task):
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    print(f"[+] Added task: {task}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("[!] No tasks yet.")
        return
    for i, t in enumerate(tasks, 1):
        status = "✔️" if t["done"] else "❌"
        print(f"{i}. {status} {t['task']}")

def mark_done(index):
    tasks = load_tasks()
    try:
        tasks[index]["done"] = True
        save_tasks(tasks)
        print(f"[✓] Marked task {index+1} as done.")
    except IndexError:
        print("[!] Invalid task index.")

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python main.py todo \"Your task\"   → add task")
        print("  python main.py list                → list tasks")
        print("  python main.py done <index>        → mark task done")
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "todo" and len(sys.argv) > 2:
        add_task(" ".join(sys.argv[2:]))
    elif command == "list":
        list_tasks()
    elif command == "done" and len(sys.argv) == 3:
        try:
            idx = int(sys.argv[2]) - 1
            mark_done(idx)
        except ValueError:
            print("[!] Index must be a number.")
    else:
        print("[!] Unknown command or missing arguments.")

if __name__ == "__main__":
    main()
