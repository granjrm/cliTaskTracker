import textwrap
from datetime import datetime

STATUSES = ['todo', 'in-progress', 'done']

class Task:
    def __init__(self, task_id: int, desc: str, status: str=STATUSES[0]):
        self.id = task_id
        self.status = status
        self.description = desc

        self.last_updated = None
        self.creation_date = get_formatted_date_now()

    def to_dict(self):
        return {
            str(self.id): {
                'id': self.id,
                'status': self.status,
                'description': self.description,
                'last_updated': self.last_updated,
                'creation_date': self.creation_date
            }
        }

def get_formatted_date_now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def format_task(task: dict):
    max_status = max(len(s) for s in STATUSES)
    header = f'[ID: {task['id']}] {task['status']}'
    body1 = f'Created: {task['creation_date']}'
    body2 = f'Last Updated: {task['last_updated'] or 'Never'}'
    main_body = textwrap.fill(
        task['description'],
        width=60,
        initial_indent="      ",
        subsequent_indent="      "
    )

    return f"{header}\n{body1}\n{body2}\n{main_body}\n"