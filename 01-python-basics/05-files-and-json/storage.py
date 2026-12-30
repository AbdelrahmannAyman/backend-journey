import json


def load_students(path):
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def add_student(path, name, grade):
    data = load_students(path)
    with open(path, 'w') as f:
        data.append({'name': name, 'grade': grade})
        json.dump(data, f)
