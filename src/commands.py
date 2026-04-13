from .models import Task
from .storage import load_tasks, load_tasks_index, save_tasks, save_tasks_index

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
