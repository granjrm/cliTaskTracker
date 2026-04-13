from os import path
import json

TASKS_FILE = "tasks.json"
TASKS_INDEX_FILE = 'tasks_index.json'

def load_tasks() -> dict:
    if not path.exists(TASKS_FILE):
        return {}
    with open(TASKS_FILE, 'r') as file:
        return json.load(file)

def load_tasks_index() -> dict:
    if not path.exists(TASKS_INDEX_FILE):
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
