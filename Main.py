import argparse
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"
TASKS_INDEX_FILE = 'tasks_index.json'

class Task:
    def __init__(self):
        self.id = None
        self.name = None
        self.description = None
        self.status = None
        self.last_updated = None
        self._creation_date = None

    def update(self, attribute):
        pass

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

# Json file saving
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

def save_tasks():
    pass

def save_tasks_index():
    pass

# Inputs
def add_task(name, desc):
    pass

def delete_task(task_id, name):
    pass

def list_tasks(filters):
    pass

def update_task(identifier, attribute, value):
    pass


def main():
    # Parsing
    parser = argparse.ArgumentParser(prog="Task Tracker",)
    subparser = parser.add_subparsers(dest="command")

    add_parser = subparser.add_parser('add', help='Creates a new task')
    add_parser.add_argument('-n', '--name', type=str, help='Task name')
    add_parser.add_argument('-d', '--description', type=str, help='Task description')

    delete_parser = subparser.add_parser('delete', help='Deletes a task')
    delete_parser.add_argument('-i', '--id', type=int, help='Deletes a task by its id')
    delete_parser.add_argument('-n', '--name', type=str, help='Deletes a task by its name')

    list_parser = subparser.add_parser('list', help='Lists tasks')
    list_parser.add_argument('-d', '--done', action='store_true', help='Lists all tasks that are done')
    list_parser.add_argument('-a', '--all', action='store_true', help='Lists all tasks')
    list_parser.add_argument('-t', '--todo', action='store_true', help='Lists all tasks that are todo')
    list_parser.add_argument('-i', '--in-progress', action='store_true', help='Lists all tasks that are in-progress')

    update_parser = subparser.add_parser('update', help='Updates a attribute of a task')
    update_parser.add_argument('identifier', type=str, help='Task name or its id')
    update_parser.add_argument('attribute', type=str, help='The attribute to update')
    update_parser.add_argument('value', type=str, help='The new value to change it to')

    args = parser.parse_args()

    # Routing
    if args.command == 'add':
        add_task(args.name, args.description)

    if args.command == 'delete':
        delete_task(args.id, args.name)

    if args.command == 'list':
        filters = {
            'all': args.all,
            'done': args.done,
            'todo': args.todo,
            'in-progress': args.inprogress
        }
        list_tasks(filters)

    if args.command == 'update':
        update_task(args.identifier, args.attribute, args.value)


if __name__ == "__main__":
    main()