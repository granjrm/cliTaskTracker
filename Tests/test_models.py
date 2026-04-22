from src.models import Task

def test_task_custom_name():
    task = Task(1, 'Buy milk')
    assert task.description == 'Buy milk'

def test_task_default_status():
    task = Task(1, '')
    assert task.status == 'todo'

def test_task_to_dict_has_string_key():
    task = Task(1, '')
    d = task.to_dict()
    assert '1' in d