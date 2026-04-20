from os import path
import json

TASKS_FILE = "tasks.json"

def load_tasks() -> dict:
    if not path.exists(TASKS_FILE):
        return {}
    with open(TASKS_FILE, 'r') as file:
        return json.load(file)

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as outfile:
        json.dump(tasks, outfile)
    return True