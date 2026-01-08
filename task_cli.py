import sys
from task_service import add_task, list_tasks, mark_done, update_task, delete_task, show_help, mark_in_progress

def main():
    if len(sys.argv) < 2 :
        print("Usage: python task_cli.py <command>")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Usage: python task_cli.py add \"task description\"")
            return
        description = sys.argv[2]
        add_task(description)

    elif command == "list":
        if len(sys.argv) == 3:
            list_tasks(sys.argv[2])
        else:
            list_tasks()

    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Usage: python task_cli.py mark-in-progress <id>")
            return
        mark_in_progress(int(sys.argv[2]))

    elif command == "mark-done":
        if len(sys.argv) < 3:
            print("Usage: python task_cli.py mark-in-progress <id>")
            return
        mark_done(int(sys.argv[2]))

    elif command == "update":
        if len(sys.argv) < 4:
            print("Usage: python task_cli.py update <id> <description>")
            return

        update_task(int(sys.argv[2]), sys.argv[3])

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Usage: python task_cli.py delete <id>")
            return
        delete_task(int(sys.argv[2]))

    elif command == "help":
        show_help()


    else:
        print(f'Command : {command} not found. command help')

if __name__ == "__main__":
    main()


