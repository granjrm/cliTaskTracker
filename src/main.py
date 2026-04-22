import argparse

from src.commands import add_task, delete_task, delete_task_status, update_description, update_status, list_tasks
from src.models import format_task


def build_parser() -> argparse.ArgumentParser:
    # Parsing
    parser = argparse.ArgumentParser(prog="Task Tracker", )
    subparser = parser.add_subparsers(dest="command")

    add_parser = subparser.add_parser('add', help='Creates a new task')
    add_parser.add_argument('description', type=str, help='Task description')

    delete_parser = subparser.add_parser('delete', help='Deletes a task')
    delete_parser.add_argument('id', type=int, help='By id. ID:0 = ALL')

    delete_statuses_parser = subparser.add_parser('delete-statuses', help='Deletes a task if it has a status')
    delete_statuses_parser.add_argument('status', type=str, help='The status tasks to delete')

    update_desc_parser = subparser.add_parser('update-desc', help='Updates a task')
    update_desc_parser.add_argument('id', type=int)
    update_desc_parser.add_argument('description', type=str, help='Changes the description of a task')

    update_status_parser = subparser.add_parser('update-status', help='Updates a task')
    update_status_parser.add_argument('id', type=int)
    update_status_parser.add_argument('status', type=str, help='Changes the description of a task')

    list_parser = subparser.add_parser('list', help='Lists tasks by a identifier')
    list_parser.add_argument('identifier', help='Lists task by a group (STATUSES)')

    return parser

def main():
    args = build_parser().parse_args()

    # Routing
    if args.command == 'add':
        result = add_task(args.description)
        print(f'Added task (ID: {result})')

    if args.command == 'delete':
        try:
            result = delete_task(args.id)
            print(f"Deleted task ID: {args.id}")
        except NameError:
            print("Could not find selected task")

    if args.command == 'delete-statuses':
       try:
           result = delete_task_status(str.lower(args.status))
           print(f"Cleared tasks with statuses {args.status}")
       except ValueError:
           print('Invalid task status')

    if args.command == 'update-desc':
        result = update_description(args.id, args.description)
        print(format_task(result))

    if args.command == 'update-status':
        try:
            result = update_status(args.id, args.status)
            print(format_task(result))
        except NameError:
            print('Could not find task')
        except ValueError:
            print('Invalid task status')

    if args.command == 'list':
        result = list_tasks(args.identifier)
        if result == 'No tasks':
            print(result)
        else:
            print('\n'.join(result))

if __name__ == "__main__":
    main()