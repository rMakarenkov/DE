class TaskManager:
    def __init__(self):
        self.tasks = []  # Список задач в формате {"id": str, "name": str, "priority": int}

    def add_task(self, id: str, name: str, priority: int):
        self.tasks.append({"id": id, "name": name, "priority": priority})

    def get_next_task(self) -> dict:
        if not self.tasks:
            return None
        # Находим задачу с наименьшим приоритетом (1 > 2 > 3)
        highest_priority_task = min(self.tasks, key=lambda x: x["priority"])
        self.tasks.remove(highest_priority_task)
        return highest_priority_task

    def remove_task(self, id: str):
        self.tasks = [task for task in self.tasks if task["id"] != id]

    def get_tasks_sorted(self) -> list:
        return sorted(self.tasks, key=lambda x: x["priority"])

    # Дополнительный метод для печати
    def print_tasks(self):
        for task in self.tasks:
            print(f"ID: {task['id']}, Name: {task['name']}, Priority: {task['priority']}")


manager = TaskManager()
manager.add_task("T1", "Проверить сервер", 2)
manager.add_task("T2", "Починить базу", 1)
manager.add_task("T3", "Написать код", 2)

print(manager.get_next_task())  # {"id": "T2", "name": "Починить базу", "priority": 1}
print(manager.get_tasks_sorted())  # [{'id': 'T1', 'name': 'Проверить сервер', 'priority': 2}, {'id': 'T3', 'name': 'Написать код', 'priority': 2}]