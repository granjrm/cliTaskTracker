import argparse
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"
TASKS_INDEX_FILE = 'tasks_index.json'
STATUSES = ['todo', 'in-progress', 'done']

class Task:
    def __init__(self, task_id, name, desc):
        self.id = task_id
        self.name = name
        self.description = desc
        self.status = STATUSES[0] # DEFAULT
        self._creation_date = get_formatted_date()
        self.last_updated = None

    def update(self, attribute, value):
        valid_attribute = ['name', 'description', 'status']

        if attribute not in valid_attribute:
            print(f"Invalid attribute to change ({attribute})")
            return

        setattr(self, attribute, value)
        self.last_updated = get_formatted_date()

    def to_dict(self):
        return {
            self.id: {
                'name': self.name,
                'description': self.description,
                'status': self.status,
                'creation_date': self._creation_date,
                'last_updated': self.last_updated,
            }
        }

    def to_index_dict(self):
        return {
            self.name: self.id
        }

def build_parser() -> argparse.ArgumentParser:
    # Parsing
    parser = argparse.ArgumentParser(prog="Task Tracker", )
    subparser = parser.add_subparsers(dest="command")

    add_parser = subparser.add_parser('add', help='Creates a new task')
    add_parser.add_argument('-n', '--name', type=str, help='Task name')
    add_parser.add_argument('-d', '--description', type=str, help='Task description')

    delete_parser = subparser.add_parser('delete', help='Deletes a task')
    delete_parser.add_argument('-i', '--id', type=int, help='Deletes a task by its id')
    delete_parser.add_argument('-n', '--name', type=str, help='Deletes a task by its name')
    delete_parser.add_argument('-s', '--statuses', type=str, help='Deletes all tasks that has a certain status')
    delete_parser.add_argument('-a', '--all', action='store_true', help='Deletes ALL tasks')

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

def get_formatted_date() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# JSON file saving
def load_tasks() -> dict:
    if not os.path.exists(TASKS_FILE):
        return {}
    with open(TASKS_FILE, 'r') as file:
        return json.load(file)

def load_tasks_index() -> dict:
    if not os.path.exists(TASKS_INDEX_FILE):
        return {}
    with open(TASKS_INDEX_FILE, 'r') as file:
        return json.load(file)

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as outfile:
        json.dump(tasks, outfile)
    return True

def save_tasks_index(tasks):
    with open(TASKS_INDEX_FILE, 'w') as outfile:
        json.dump(tasks, outfile)
    return True

# Inputs
def add_task(name, desc):
    tasks = load_tasks()
    tasks_index = load_tasks_index()

    task_id = max(map(int, tasks.keys()), default=0) + 1
    new_task = Task(task_id, name, desc)

    if not tasks:
        tasks = new_task.to_dict()
    else:
        tasks = tasks | new_task.to_dict()

    if not tasks_index:
        tasks_index = new_task.to_index_dict()
    else:
        tasks_index = tasks_index | new_task.to_index_dict()

    save_tasks(tasks)
    save_tasks_index(tasks_index)
    print(f'Saved task (ID: {task_id})')

# filters Definition:
# Dict {'name': str, 'id': int, 'status': str, 'all': boolean}
def delete_task(filters):
    tasks = load_tasks()
    tasks_index = load_tasks_index()

    if not any(filters.values()):
        print('Requires an argument')
        return

    if filters['name']:
        task = tasks_index.get(filters['name'])
        if task:
            print(task)
        else:
            print('no')

    if filters['id']:
        pass

    if filters['status']:
        pass

    if filters['all']:
        pass

# filters Definition:
# Dict {'all': boolean, 'done': boolean, 'todoo': boolean, 'in-progress': boolean}
# ( 'todoo' isn't actually 'todoo' it is 'todoo' without the extra o at the end )
def list_tasks(filters):
    no_filters = not any(filters.values())
    if filters['all'] or no_filters:
        print('all')

    if filters['done']:
        print('done')

    if filters['todo']:
        print('todo')

    if filters['in-progress']:
        print('in-progress')

def update_task(identifier, attribute, value):
    pass

def info_task(identifier, attribute):
    pass

def main():
    args = build_parser().parse_args()

    # Routing
    if args.command == 'add':
        add_task(args.name, args.description)

    if args.command == 'delete':
        filters = {
            'name': args.name,
            'id': args.id,
            'status': args.statuses,
            'all': args.all
        }
        delete_task(filters)

    if args.command == 'list':
        filters = {
            'all': args.all,
            'done': args.done,
            'todo': args.todo,
            'in-progress': args.in_progress
        }
        list_tasks(filters)

    if args.command == 'update':
        update_task(args.identifier, args.attribute, args.value)

    if args.command == 'info':
        info_task(args.identifier, args.attribute)

if __name__ == "__main__":
    main()