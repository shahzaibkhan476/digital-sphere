tasks = []

while True:
    print("\nSimple Task Manager")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. Mark Complete")
    print("4. Show Tasks")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"task": task, "done": False})

    elif choice == "2":
        for i, t in enumerate(tasks):
            print(i, t["task"])
        index = int(input("Enter index to delete: "))
        tasks.pop(index)

    elif choice == "3":
        for i, t in enumerate(tasks):
            print(i, t["task"])
        index = int(input("Enter index to mark complete: "))
        tasks[index]["done"] = True

    elif choice == "4":
        for t in tasks:
            status = "✓" if t["done"] else "✗"
            print(f"{status} {t['task']}")

    elif choice == "5":
        break

    else:
        print("Invalid choice")