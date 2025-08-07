# Simple To-Do List App with Add, View, Update, and Delete using a while loop

tasks = []  # List to store tasks

while True:
    print("\n Welcome to To-Do List Menu")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        if not tasks:
            print("No tasks found.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

    elif choice == "2":
        new_task = input("Enter the new task: ")
        tasks.append(new_task)
        print(" Task added Successfully...!")

    elif choice == "3":
        if not tasks:
            print("No tasks to update.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            try:
                task_num = int(input("Enter the number of the task to update: "))
                if 1 <= task_num <= len(tasks):
                    new_text = input("Enter the new task text: ")
                    tasks[task_num - 1] = new_text
                    print(" Task updated Successfully...! ")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "4":
        if not tasks:
            print("No tasks to delete.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            try:
                task_num = int(input("Enter the number of the task to delete: "))
                if 1 <= task_num <= len(tasks):
                    deleted = tasks.pop(task_num - 1)
                    print(f" Task '{deleted}' deleted!")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "5":
        print("Goodbye...! The end of a to do list")
        break

    else:
        print(" Invalid choice. Please enter a number from 1 to 5.")
