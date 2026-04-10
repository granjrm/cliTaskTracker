import argparse
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"
STATUSES = ['in-progress', 'done', 'todo',]

def logger(func):
    def wrapper(*args, **kwargs):
        print(f'Calling {func.__name__} with {args} {kwargs}')
        result = func(*args, **kwargs)
        print(f'{func.__name__} returned {result}')
        return result
    return wrapper

class Task:
    def __init__(self, given_id, desc):
        self.id = given_id
        self.description = desc

        self.status = STATUSES[3]
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.updated_at = None

    def to_dict(self):
        return {
            self.id : {
                'status': self.status,
                'description': self.description,
                'created_at': self.created_at,
                'updated_at': self.updated_at,
            },
        }

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as outfile:
        json.dump(tasks, outfile)
    return True

def load_tasks() -> dict:
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as file:
            tasks = json.load(file)
            return tasks
    else:
        return {}

def add_task(args: str): # args - description
    tasks = load_tasks()

    new_id = max(int(k) for k in tasks.keys()) + 1 if tasks else 1
    new_task = Task(new_id, args).to_dict()

    if not tasks:
        tasks = new_task
    else:
        tasks = tasks | new_task

    save_tasks(tasks)
    print(f'Task added successfully (ID: {new_id})')

def update_task(args: str):
    tasks = load_tasks()

    if not args[0] in tasks:
        return

def delete_task(args: str):
    tasks = load_tasks()

    if args == 'all':
        save_tasks({}) # clears the dictionary

    if not args in tasks:
        return

    tasks.pop(args)
    save_tasks(tasks)
    print(f'Deleted id {args}')

def get_tasks(args: list):
    if args == 'all':
        tasks = load_tasks()
        print(tasks)

    if args!= 'done' or args !='todo' or args !='in-progress':
        pass

def main():
    parser = argparse.ArgumentParser(description='Task Tracker')

    parser.add_argument('-t', '--tasks', type=str, help='Tasks JSON file')
    parser.add_argument('-a', '--add', type=str, help='Add task')
    parser.add_argument('-u', '--update', type=str, nargs=2, help='Update task')
    parser.add_argument('-d', '--delete', type=str, help='Delete task')

    args = parser.parse_args()

    print("Not here")

    if args.add:
        add_task(args.add)

    if args.update:
        update_task(args.update)

    if args.tasks:
        get_tasks(args.tasks)

    if args.delete:
        delete_task(args.delete)

if __name__ == '__main__':
    main()