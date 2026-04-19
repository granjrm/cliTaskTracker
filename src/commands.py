from src.models import Task, CommandMessage
from src.storage import load_tasks, load_tasks_index, save_tasks, save_tasks_index

def confirmation_prompt():
    response = input('Are you sure? [y/N]: ').lower()
    if response in ['y', 'ye', 'yes']:
        return 'yes'
    elif response in ['n', 'no']:
        return 'no'
    else:
        return False

def add_task(name, desc):
    tasks = load_tasks()
    tasks_index = load_tasks_index()

    task_id = max(map(int, tasks.keys()), default=0) + 1
    new_task = Task(task_id, name or 'Task' + str(task_id), desc)

    if not tasks:
        tasks = new_task.to_dict()
    else:
        tasks = tasks | new_task.to_dict()

    if not tasks_index:
        tasks_index = new_task.index
    else:
        tasks_index = tasks_index | new_task.index

    save_tasks(tasks)
    save_tasks_index(tasks_index)

    return CommandMessage(msg=f'Created new task (ID: {task_id})')

# filters Definition:
# Dict {'name': str, 'id': int, 'status': str, 'all': boolean}
def delete_task(filters) -> CommandMessage:
    tasks = load_tasks()
    tasks_index = load_tasks_index()

    if not tasks:
        return CommandMessage(msg='No tasks to delete')

    if filters['name']:
        task_index = tasks_index.get(filters['name'])
        task = tasks.get(str(task_index))

        if task_index and task:
            tasks_index.pop(task['name'])
            tasks.pop(str(task_index))
        else:
            return CommandMessage(msg='Could not find task from name', error=True)

    elif filters['id']:
        task = tasks.get(str(filters['id']))

        if task:
            task_index = tasks_index.get(task['name'])

            tasks_index.pop(task['name'])
            tasks.pop(str(task_index))
        else:
            return CommandMessage(msg=f'Invalid task id (Requested ID: {filters['id']})', error=True)

    elif filters['status']:
        tasks_to_delete = []
        for i, task in tasks.items():
            if task['status'] == filters['status']:
                tasks_to_delete.append(i)

        for task_id in tasks_to_delete:
            task = tasks.get(str(task_id))
            task_index = tasks_index.get(task['name'])

            if tasks and tasks_index:
                tasks_index.pop(task['name'])
                tasks.pop(str(task_index))
            else:
                return CommandMessage(msg='Issue with task indexing and tasks')

    elif filters['all']:
        response = confirmation_prompt()

        if response == 'yes':
            tasks_to_delete = []
            for i, task in tasks.items():
                tasks_to_delete.append(i)

            for task_id in tasks_to_delete:
                task = tasks.get(str(task_id))
                task_index = tasks_index.get(task['name'])

                if tasks and tasks_index:
                    tasks_index.pop(task['name'])
                    tasks.pop(str(task_index))
                else:
                    return CommandMessage(msg='Issue with task indexing and tasks')
        elif response == 'no':
            return CommandMessage(msg='Canceled action')
        else:
            return CommandMessage(msg='Invalid input', error=True)

    save_tasks(tasks)
    save_tasks_index(tasks_index)

    return CommandMessage(msg='Deleted task')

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
    tasks = load_tasks()
    tasks_index = load_tasks_index()

def info_task(identifier, attribute):
    pass
