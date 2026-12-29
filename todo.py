tasks = []

def add_task():
    task = input("Enter a task: ").strip()

    if not task:
        print("Error: Task cannot be empty!")
        return

    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")
def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    completed_count = 0
    pending_count = 0

    print("\n===== YOUR TASKS =====")

    for i, task in enumerate(tasks, start=1):
        if task["completed"]:
            status = "Completed"
            completed_count += 1
        else:
            status = "Pending"
            pending_count += 1

        print(f"{i}. {task['task']} [{status}]")

    print("\n===== TASK SUMMARY =====")
    print(f"Total Tasks: {len(tasks)}")
    print(f"Completed: {completed_count}")
    print(f"Pending: {pending_count}")
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{i}. {task['task']} - {status}")

def complete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to complete: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n===== TO-DO APPLICATION =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
