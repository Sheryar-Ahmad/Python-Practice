import os

FILE_NAME = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    tasks = []
    with open(FILE_NAME, "r") as f:
        for line in f:
            tasks.append(line.strip())
    return tasks

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
        return
    print("\n--- TASKS ---")
    for i in range(len(tasks)):
        print(f"{i + 1}. {tasks[i]}")
    print("-------------")

def add_task(tasks, task):
    tasks.append("[ ] " + task)
    save_tasks(tasks)
    print("Added:", task)

def complete_task(tasks, index):
    if index < 1 or index > len(tasks):
        print("Invalid task number.")
        return
    i = index - 1
    if tasks[i].startswith("[x]"):
        print("Task is already completed.")
        return
    tasks[i] = "[x]" + tasks[i][3:]
    save_tasks(tasks)
    print("Completed:", tasks[i])

def delete_task(tasks, index):
    if index < 1 or index > len(tasks):
        print("Invalid task number.")
        return
    removed = tasks.pop(index - 1)
    save_tasks(tasks)
    print("Deleted:", removed)


if __name__ == "__main__":
    tasks = load_tasks()

    add_task(tasks, "Practice Python")
    add_task(tasks, "Push code to GitHub")
    add_task(tasks, "Revise arrays")

    show_tasks(tasks)

    complete_task(tasks, 1)
    delete_task(tasks, 3)

    show_tasks(tasks)
