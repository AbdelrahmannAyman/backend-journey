# Problem: Student Service (Dependency Inversion Principle)
#
# StudentService creates its own storage, so it is stuck with JSON files.
# We can't change the storage without editing StudentService.
#
# account JsonStorage:
#     def save(self, student):
#         print(f"saved {student} to a JSON file")
#
#
# account StudentService:
#     def __init__(self):
#         self.storage = JsonStorage()
#
#     def register(self, name):
#         self.storage.save(name)
#
# Rewrite it.
# - Make an abstract account Storage with save(student)
# - JsonStorage prints: saved Ali to a JSON file
# - MemoryStorage keeps the students in a list called students
# - StudentService works with any storage
# - register raises ValueError if the name is empty
from abc import ABC, abstractmethod


# Write your classes here
class Storage(ABC):
    @abstractmethod
    def save(self, student): pass


class JsonStorage(Storage):
    def save(self, student):
        print(f"saved {student} to a JSON file")


class MemoryStorage(Storage):
    def __init__(self):
        self.students = []

    def save(self, student):
        self.students.append(student)


class StudentService:
    def __init__(self, storage: Storage):
        self.storage = storage

    def register(self, name):
        if not name:
            raise ValueError('the name is empty')
        self.storage.save(name)


if __name__ == "__main__":
    service = StudentService(JsonStorage())
    service.register("Ali")  # saved Ali to a JSON file

    memory = MemoryStorage()
    service = StudentService(memory)
    service.register("Sara")
    service.register("Mona")
    print(memory.students)  # ['Sara', 'Mona']

    try:
        service.register("")
    except ValueError as e:
        print("Error:", e)  # Error: your message

    print(memory.students)  # ['Sara', 'Mona']
    first = MemoryStorage()
    second = MemoryStorage()
