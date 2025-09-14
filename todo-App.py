def task():
    tasks = []   # empty list
    print("--------Welcome to To-Do App------")

    total_task = int(input("Enter the number of tasks you want to do: "))
    for i in range(1, total_task + 1):
        task_name = input(f"Enter task {i}: ")
        tasks.append(task_name)

    print(f"Today's tasks are:\n{tasks}")

    while True:
        operation = int(input("\nChoose operation:\n1. Add\n2. Update\n3. Delete\n4. Exit\n5. View\n"))
        
        if operation == 1:
            add = input("Enter the task you want to add: ")
            tasks.append(add)
            print(f"Task '{add}' has been successfully added...")

        elif operation == 2:
            update = input("Enter the task name you want to update: ")
            if update in tasks:
                new_task = input("Enter the new task: ")
                index = tasks.index(update)
                tasks[index] = new_task
                print(f"Task '{update}' has been successfully updated to '{new_task}'...")
            else:
                print("Task not found!")

        elif operation == 3:
            delete = input("Enter the task that you want to delete: ")
            if delete in tasks:
                tasks.remove(delete)
                print(f"Task '{delete}' has been successfully deleted...")
            else:
                print("Task not found!")

        elif operation == 4:
            print("Exiting the To-Do App...")
            break

        elif operation == 5:
            print(f"Your tasks are:\n{tasks}")

        else:
            print("Invalid operation...")

if __name__ == "__main__":
    task()
