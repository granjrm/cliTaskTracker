import argparse

from src.commands import add_task, delete_task, list_tasks, update_task, info_task

def build_parser() -> argparse.ArgumentParser:
    # Parsing
    parser = argparse.ArgumentParser(prog="Task Tracker", )
    subparser = parser.add_subparsers(dest="command")

    add_parser = subparser.add_parser('add', help='Creates a new task')
    add_parser.add_argument('-n', '--name', type=str, help='Task name')
    add_parser.add_argument('-d', '--description', type=str, help='Task description')

    delete_parser = subparser.add_parser('delete', help='Deletes a task')
    delete_parser = delete_parser.add_mutually_exclusive_group(required=True)
    delete_parser.add_argument('-i', '--id', type=int, help='Deletes a task by its id')
    delete_parser.add_argument('-n', '--name', type=str, help='Deletes a task by its name')
    delete_parser.add_argument('-s', '--statuses', type=str, help='Deletes ALL tasks that has a certain status')
    delete_parser.add_argument('--all', action='store_true', help='Deletes ALL tasks')

    list_parser = subparser.add_parser('list', help='Lists tasks')
    list_parser.add_argument('-d', '--done', action='store_true', help='Lists all tasks that are done')
    list_parser.add_argument('-a', '--all', action='store_true', help='Lists all tasks')
    list_parser.add_argument('-t', '--todo', action='store_true', help='Lists all tasks that are todo')
    list_parser.add_argument('-i', '--in-progress', action='store_true', help='Lists all tasks that are in-progress')

    update_parser = subparser.add_parser('update', help='Updates a attribute of a task')
    update_parser.add_argument('identifier', type=str, help='Task name or its id')
    update_parser.add_argument('attribute', type=str, help='The attribute to update')
    update_parser.add_argument('value', type=str, help='The new value to change it to')

    info_parser = subparser.add_parser('info', help='Gets the details of a specific task')
    info_parser.add_argument('identifier', type=str, help='Task name or its id')
    info_parser.add_argument('-a', '--attribute', type=str, help='Task name or its id')

    return parser

def main():
    args = build_parser().parse_args()

    # Routing
    if args.command == 'add':
        print(add_task(args.name, args.description).message)

    if args.command == 'delete':
        filters = {
            'name': args.name,
            'id': args.id,
            'status': args.statuses,
            'all': args.all
        }
        print(delete_task(filters).message)

    if args.command == 'list':
        filters = {
            'all': args.all,
            'done': args.done,
            'todo': args.todo,
            'in-progress': args.in_progress
        }
        list_tasks(filters)

    if args.command == 'update':
        print(update_task(args.identifier, args.attribute, args.value))

    if args.command == 'info':
        info_task(args.identifier, args.attribute)

if __name__ == "__main__":
    main()