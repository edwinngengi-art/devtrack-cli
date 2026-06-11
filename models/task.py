class Task:
    def __init__(self, task_id, title, project_id, completed=False):
        self.task_id = task_id
        self.title = title
        self.project_id = project_id
        self.completed = completed

    def mark_complete(self):
        self.completed = True

    def to_dict(self):
        return {
            "id": self.task_id,
            "title": self.title,
            "project_id": self.project_id,
            "completed": self.completed
        }