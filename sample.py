
def add_task(tasks, title):
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "completed": False
    }
//python code
//title
    tasks.append(task)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\n----- YOUR TASKS -----")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        print(f'{task["id"]}. {task["title"]} - {status}')


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            print("Task marked as completed!")
            return

    print("Task not found!")
//Task not found 

def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            print("Task deleted!")
            return

    print("Task not found!")
    print("done successfully")
