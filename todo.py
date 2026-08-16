tasks = []
print("To Do list Application")

def add_task():   
    description = input("Enter your task :")

    task = {
    "description": description,
    "completed": False
}
    
    tasks.append(task)
    print("Task added succesfully")
    

def view_tasks():
    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['description']} - {status}")
        
def mark_task_completed():   
    try:
        task_number = int(input("Enter your task number : "))


        if 1 <= task_number <= len(tasks):
            index = task_number - 1
            task = tasks[index] 
            task["completed"] = True
            print("Task marked as completed successfully!")
        else:
            print("invalid task number:")
        
    except ValueError:
        print("Please enter a valid number.")
        
        
def delete_task():
    try:
        task_number = int(input("Enter your task number: "))
        if 1 <= task_number <= len(tasks):
            index = task_number - 1
            task = tasks.pop(index)
            print("Task deleted successfully!")
        else:
            print("invalid task number:")
    except ValueError:
        print("Please Enter a valid number.")
        
while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        mark_task_completed()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
  
# add_task()
# view_tasks()
# mark_task_completed()
# view_tasks()
# delete_task()
# view_tasks()

