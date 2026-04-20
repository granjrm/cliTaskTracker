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