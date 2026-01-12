import json
from datetime import datetime, timedelta 

headings = ["Title", "Status", "Priority","Due Date","Time Left"]

def deadline(due_date):
    to_add = timedelta(hours=23, minutes=59, seconds=59)
    due_date_ext = datetime.strptime(due_date,"%A, %b %d, %Y") + to_add
    remaining = due_date_ext - datetime.now() 
    return f"{remaining.days} days remaining and {remaining.seconds // 3600} hours" if remaining.days >= 0 and remaining.seconds > 0 else "Past due date"    

def save_tasks_file(task_list):
    with open("local_tasks.json", "w") as file:
        json.dump(task_list, file, indent=4)
    

def load_tasks_file():
    try:
        with open("local_tasks.json", "r") as file:
            content = json.load(file)
            return content
    except FileNotFoundError:
        return []

def add_task(title, descrip, due_date=None, priority=None, completed=False):
    task = {
        "title": title,
        "description": descrip,
        "due_date": due_date,
        "priority": priority,
        "completed": completed
    }
    return task

def delete_task(task_list, task_index):
    if 0 <= task_index < len(task_list):
        del task_list[task_index]
        print("Task deleted successfully.\n")
    else:
        print("Invalid task index.")

def edit_task(task_list, task_index, title=None, descrip=None, due_date=None, priority=None, completed=None):
    if 0 <= task_index < len(task_list):
        task = task_list[task_index]
        if title is not None:
            task[0] = title
        if descrip is not None:
            task[1] = descrip
        if due_date is not None:
            task[2] = due_date
        if priority is not None:
            task[3] = priority
        if completed is not None:
            task[4] = completed
    else:
        print("Invalid task index.")

def show_tasks_full(task_list):
    print("=========== Full Task List: ===========\n")
    for index, task in enumerate(task_list):
        status = "Done" if task["completed"] else "Pending"
        print(f"{index + 1}. {task['title']} - {status}")
        print(f"   Description: {task['description']}")
        if task["due_date"]:
            print(f"   Due Date: {task['due_date']} ({deadline(task['due_date'])})") 
        if task["priority"]:
            print(f"   Priority: {task['priority']}")
        print()

def show_tasks_summary(task_list):
    print("=========== Task List Summary: ===========\n")
    for index, task in enumerate(task_list):
        status = "Done" if task["completed"] else "Pending"
        print(f"{index + 1}. {task['title']} - {status} - {deadline(task['due_date'])}")
    print()


task_list = load_tasks_file()

def main():
    print("Task Manager App:\n")
    while True:
        print("Choose an option by entering the corresponding number:")
        print("1. Add Task")
        print("2. Edit Task")
        print("3. Delete Task")
        print("4. View Tasks")
        print("5. Exit\n")
        input_option = input()
        match input_option:
            case "1":
                print("\n =========== Adding a New Task ===========\n")
                title = input("Enter task title: ")
                descrip = input("Enter task description: ")
                due_date = input("Enter due date (optional) - [dd/mm/yyyy]: ")
                priority = input("Enter priority (optional) - [Low, Medium, High, Urgent]: ")
                task = add_task(title, descrip, due_date, priority)
                task_list.append(task)
                print("Task added successfully.\n\n")

            case "2":
                show_tasks_summary(task_list)
                print("=========== Editing Task ===========\n")
                task_index = int(input("Enter the task number to edit: ")) - 1
                title = input("Enter new title (leave blank to keep current): ")
                descrip = input("Enter new description (leave blank to keep current): ")
                due_date = input("Enter new due date (leave blank to keep current): ")
                priority = input("Enter new priority (leave blank to keep current): ")
                completed_input = input("Is the task completed? (yes/no/leave blank to keep current): ")
                completed = None
                if completed_input.lower() == "yes":
                    completed = True
                elif completed_input.lower() == "no":
                    completed = False
                edit_task(task_list, task_index, title or None, descrip or None, due_date or None, priority or None, completed)
                print("Task edited successfully.\n")

            case "3":
                show_tasks_summary(task_list)
                print("=========== Deleting Task ===========")
                task_index = int(input("Enter the task number to delete: ")) - 1
                delete_task(task_list, task_index)
                
            case "4":
                print("View Tasks:")
                print("1. Full Details")
                print("2. Summary\n")
                view_option = input("Choose an option: ")
                if view_option == "1":
                    show_tasks_full(task_list)
                elif view_option == "2":
                    show_tasks_summary(task_list)
                else:
                    print("Invalid option.")

            case "5":
                print("=========== Saving tasks entered.... ===========")
                save_tasks_file(task_list)
                print("Tasks saved. Exiting the application.\n")
                break

            case _:
                print("Invalid option. Please input a valid option.")

if __name__ == "__main__":
    main()