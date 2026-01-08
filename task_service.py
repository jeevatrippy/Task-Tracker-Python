import json
from pathlib import Path
import datetime

FILE_PATH = Path("task.json")


def load_task():
    if not FILE_PATH.exists():
        return []
    return  json.loads(FILE_PATH.read_text())


def save_task(task):
    FILE_PATH.write_text(json.dumps(task, indent=4))


def add_task(description):
    tasks = load_task()

    task_id = 1 if not tasks else tasks[-1]["id"] + 1
    now = datetime.datetime.now()

    task = {
        "id": task_id,
        "description": description,
        "status": "todo",
        "createdAt": now.isoformat(),
        "updatedAt": now.isoformat(),
    }

    tasks.append(task)
    save_task(tasks)

    print(f"Task added successfully (ID: {task_id})")


def list_tasks(filter_status=None):
    tasks = load_task()

    if not tasks:
        print("No tasks found")

    if not filter_status:
        for task in tasks:
            print(f"Task {task['id']}: {task['description']} status: {task['status']}")


    else:
        for task in tasks:
            taskcount=0
            if task["status"] == filter_status:
                taskcount+=1
                print(f"Task {task['id']}: {task['description']} status: {task['status']}")
        if int(taskcount) == 0 :
            print(f"Task not found in {filter_status} status.")


def mark_in_progress(id):
    tasks = load_task()

    if not tasks:
        print("No tasks found")

    for task in tasks:
        if task["id"] == id:
            task["status"] = "in-progress"
            task["updatedAt"] = datetime.datetime.now().isoformat()
            save_task(tasks)
            print(f"Task {id} marked as in-progress.")
            return
    print(f"Task not found.")


def mark_done(id):
    tasks = load_task()

    if not tasks:
        print("No tasks found")

    for task in tasks:
        if task["id"] == id:
            task["status"] = "done"
            task["updatedAt"] = datetime.datetime.now().isoformat()
            save_task(tasks)
            print(f"Task {id} marked as done.")
            return
    print(f"Task not found.")


def update_task(id, description):
    tasks = load_task()
    if not tasks:
        print("No tasks found")

    for task in tasks:
        if task["id"] == id:
            task["description"] = description
            task["updatedAt"] = datetime.datetime.now().isoformat()
            save_task(tasks)
            print(f"Task {id} updated.")
            return
    print(f"Task with ID {id} not found.")


def delete_task(task_id):
    tasks = load_task()
    new_tasks = [t for t in tasks if t["id"] != task_id]

    if len(tasks) == len(new_tasks):
        print(f"Task with ID {task_id} not found.")
        return

    save_task(new_tasks)
    print(f"Task {task_id} deleted.")


def show_help():
    print(f"""

Commands:
  add "task description"         Add a new task
  list                           List all tasks
  list todo                      List todo tasks
  list in-progress               List in-progress tasks
  list done                      List completed tasks

  update <id> "new description"  Update task
  delete <id>                    Delete task

  mark-in-progress <id>          Mark task as in-progress
  mark-done <id>                 Mark task as done

  help                           Show this help message
""")


