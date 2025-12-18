def add_task(tasks):
      task_to_add = input("Write the task you want to add: ")
      tasks.append(task_to_add)
      print(f"Added new task successfully!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks in list!")
        return
    print("*** List of current tasks ***")
    for i, task in enumerate(tasks, 1): 
        print(f"{i} - {task}")

def view_instructions(instructions):
    print("*** Instructions ***")
    for i, instruction in enumerate(instructions, 1):
        print(f"{i} - {instruction}")
    

def delete_task(tasks):
    while True:
        view_tasks(tasks)
        try:
            task_to_delete = int(input("Select the number of the task to delete: "))
            if 0 < task_to_delete <= len(tasks):
                del tasks[task_to_delete-1]  
                print("Deleted task successfully!")
                break
            print("Task not found, try again!")
        except ValueError:
            print("Not a valid option! Try again")
        
def main():
    instructions = ["Add", "View", "Delete","Exit"]
    tasks = []
    while True:
        view_instructions(instructions)
        try:
            choice = int(input("Choose an action to do: "))
            match choice: 
                case 1:
                    add_task(tasks)
                case 2:
                    view_tasks(tasks)
                case 3: 
                    delete_task(tasks)
                case 4:
                    break
        except ValueError:
            print("Please enter a valid option...")

main()
