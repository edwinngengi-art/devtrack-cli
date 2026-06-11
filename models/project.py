class Project:
    def __init__(self, project_id, title, owner_id):
        self.project_id = project_id
        self.title = title
        self.owner_id = owner_id

    def to_dict(self):
        return {
            "id": self.project_id,
            "title": self.title,
            "owner_id": self.owner_id
        }