# todo.py
# Console-based To-Do List Application with Persistent Storage

# Function to load tasks from a file
def load_tasks(filename="tasks.txt"):
    try:
        with open(filename, "r") as file:
            tasks = file.readlines()
        return [task.strip() for task in tasks]  # Remove newline characters
    except FileNotFoundError:
        return []  # If file doesn't exist, return an empty list

# Function to save tasks to a file
def save_tasks(tasks, filename="tasks.txt"):
    with open(filename, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Function to view tasks
def view_tasks(tasks):
    if not tasks:
        print("\n📋 Your To-Do List is empty!")
    else:
        print("\n📋 Your To-Do List:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

# Main application
def main():
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST MENU ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            new_task = input("Enter the new task: ").strip()
            if new_task:
                tasks.append(new_task)
                save_tasks(tasks)
                print(f"✅ Task '{new_task}' added successfully!")
            else:
                print("⚠️ Task cannot be empty!")

        elif choice == "3":
            view_tasks(tasks)
            if tasks:
                try:
                    task_number = int(input("Enter the task number to remove: "))
                    if 1 <= task_number <= len(tasks):
                        removed_task = tasks.pop(task_number - 1)
                        save_tasks(tasks)
                        print(f"❌ Task '{removed_task}' removed successfully!")
                    else:
                        print("⚠️ Invalid task number!")
                except ValueError:
                    print("⚠️ Please enter a valid number!")

        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("⚠️ Invalid choice! Please enter a number between 1-4.")

if __name__ == "__main__":
    main()
