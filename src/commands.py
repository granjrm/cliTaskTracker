from src.models import Task, STATUSES, get_formatted_date_now, format_task
from src.storage import load_tasks, save_tasks

'''
Adds a task by its description
'''
def add_task(description: str):
    tasks = load_tasks()

    task_id = max(map(int, tasks.keys()), default=0) + 1
    task = Task(task_id, desc=description)

    tasks = tasks | task.to_dict()
    save_tasks(tasks)

    return task_id

'''
Deletes a task by a id
'''
def delete_task(task_id: int):
    tasks = load_tasks()

    if task_id == 0: # 0 is all
        tasks.clear()
        save_tasks(tasks)
        return tasks

    if not str(task_id) in tasks:
        raise NameError

    del tasks[str(task_id)]

    save_tasks(tasks)
    return tasks

'''
Removes ALL tasks with the a certain status
'''
def delete_task_status(status: str):
    tasks = load_tasks()

    if not status in STATUSES:
        raise ValueError

    tasks_to_delete_by_key = []
    for key, task in tasks.items():
        if task['status'] == status:
            tasks_to_delete_by_key.append(key)

    for key in tasks_to_delete_by_key:
        del tasks[key]

    save_tasks(tasks)
    return tasks

'''
Updates a task by its id to a new description
'''
def update_description(task_id: int, desc: str):
    tasks = load_tasks()

    if not str(task_id) in tasks:
        raise NameError

    task = tasks[str(task_id)]
    task['description'] = desc
    task['last_updated'] = get_formatted_date_now()

    save_tasks(tasks)
    return task

def update_status(task_id: int, status: str):
    tasks = load_tasks()

    if not str(task_id) in tasks:
        raise NameError

    if not status in STATUSES:
        raise ValueError

    task = tasks[str(task_id)]
    task['status'] = status
    task['last_updated'] = get_formatted_date_now()

    save_tasks(tasks)
    return task

def list_tasks(identifier):
    if not identifier in STATUSES and identifier != 'all':
        raise ValueError

    tasks = load_tasks()
    r_tasks = {}

    if tasks == {}:
        return 'No tasks'

    for key, task in tasks.items():
        if task['status'] == identifier:
            r_tasks[key] = task
        elif identifier == 'all':
            r_tasks[key] = task

    return [format_task(task) for task in r_tasks.values()]