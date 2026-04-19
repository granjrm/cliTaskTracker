from datetime import datetime

STATUSES = ['todo', 'in-progress', 'done']

class Task:
    def __init__(self, task_id, name, desc):
        self.id = task_id
        self.name = name
        self.description = desc
        self.status = STATUSES[0] # DEFAULT
        self._creation_date = get_formatted_date()
        self.last_updated = None

        self.index = self._to_index_dict()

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

    def _to_index_dict(self):
        return {
            self.name: self.id
        }

class CommandMessage:
    def __init__(self, msg=str, error=bool):
        self.message = msg
        self.error = error

def get_formatted_date() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")