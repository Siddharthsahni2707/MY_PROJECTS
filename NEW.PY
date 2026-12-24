'''#################################### TO DO LIST ####################################'''
    
tasks = {
        "Task 1": "Complete the project documentation",
        "Task 2": "Review the code for bugs",
        "Task 3": "Prepare for the client meeting",
        "Task 4": "Update the project timeline",
    }
def show_tasks():
    print("To Do List:")
    for task_name, task_description in tasks.items():
        print(f"- {task_name}: {task_description}")
    return tasks

def add_task(task_name, task_description):
    # function to add a new task to the list
    tasks[task_name] = task_description
    print(f"Task '{task_name}' added successfully.")
    print("Updated To Do List:")
    show_tasks()
    return tasks
def delete_task(task_name):
    tasks = show_tasks()
    if task_name in tasks:
        del tasks[task_name]
        print(f"Task '{task_name}' deleted successfully.")
    else:
        print(f"Task '{task_name}' not found.")
    return tasks
def complete_task(task_name):
    tasks = show_tasks()
    if task_name in tasks:
        print(f"Task '{task_name}' marked as completed.")
        completed_tasks = tasks[task_name]
        del tasks[task_name]
        print("completed tasks:")
        print(f"- {task_name}: {completed_tasks}")
    else:
        print(f"Task '{task_name}' not found.")
        completed_tasks = None
    return completed_tasks
def save_tasks_to_file(tasks, filename="tasks.txt"):
    with open(filename, "w") as file:
        for task_name, task_description in tasks.items():
            file.write(f"{task_name}: {task_description}\n")
    with open(filename, "r") as file:
        print("\nSaved Tasks:")
        for line in file:
            print(line, end="")
    return filename

while True:
    print("\nTo Do List Application")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Save Tasks to File")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        task_name = input("Enter the task name: ")
        task_description = input("Enter the task description: ")
        add_task(task_name, task_description)
    elif choice == "3":
        task_name = input("Enter the task name to delete: ")
        delete_task(task_name)
    elif choice == "4":
        task_name = input("Enter the task name to complete: ")
        complete_task(task_name)
    elif choice == "5":
        tasks = show_tasks()
        save_tasks_to_file(tasks)
        print("Tasks saved to file successfully.")
    elif choice == "6":
        print("Exiting the application.")
        break
    else:
        print("Invalid choice. Please try again.")