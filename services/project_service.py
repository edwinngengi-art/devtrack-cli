from services.data_manager import DataManager


class ProjectService:

    @staticmethod
    def add_user(name):
        data = DataManager.load_data()

        user = {
            "id": len(data["users"]) + 1,
            "name": name
        }

        data["users"].append(user)

        DataManager.save_data(data)

        return user

    @staticmethod
    def list_users():
        data = DataManager.load_data()
        return data["users"]

    @staticmethod
    def add_project(title, owner_id):
        data = DataManager.load_data()

        user_exists = any(
            user["id"] == owner_id
            for user in data["users"]
        )

        if not user_exists:
            return None

        project = {
            "id": len(data["projects"]) + 1,
            "title": title,
            "owner_id": owner_id
        }

        data["projects"].append(project)

        DataManager.save_data(data)

        return project

    @staticmethod
    def list_projects():
        data = DataManager.load_data()
        return data["projects"]

    @staticmethod
    def add_task(title, project_id):
        data = DataManager.load_data()

        project_exists = any(
            project["id"] == project_id
            for project in data["projects"]
        )

        if not project_exists:
            return None

        task = {
            "id": len(data["tasks"]) + 1,
            "title": title,
            "project_id": project_id,
            "completed": False
        }

        data["tasks"].append(task)

        DataManager.save_data(data)

        return task

    @staticmethod
    def list_tasks():
        data = DataManager.load_data()
        return data["tasks"]

    @staticmethod
    def complete_task(task_id):
        data = DataManager.load_data()

        for task in data["tasks"]:
            if task["id"] == task_id:
                task["completed"] = True

        DataManager.save_data(data)

    @staticmethod
    def get_user_projects(user_id):
        data = DataManager.load_data()

        projects = []

        for project in data["projects"]:
            if project["owner_id"] == user_id:
                projects.append(project)

        return projects

    @staticmethod
    def delete_task(task_id):
        data = DataManager.load_data()

        data["tasks"] = [
            task for task in data["tasks"]
            if task["id"] != task_id
        ]

        DataManager.save_data(data)

    @staticmethod
    def delete_project(project_id):
        data = DataManager.load_data()

        data["projects"] = [
            project for project in data["projects"]
            if project["id"] != project_id
        ]

        data["tasks"] = [
            task for task in data["tasks"]
            if task["project_id"] != project_id
        ]

        DataManager.save_data(data)

    @staticmethod
    def delete_user(user_id):
        data = DataManager.load_data()

        project_ids = [
            project["id"]
            for project in data["projects"]
            if project["owner_id"] == user_id
        ]

        data["users"] = [
            user for user in data["users"]
            if user["id"] != user_id
        ]

        data["projects"] = [
            project for project in data["projects"]
            if project["owner_id"] != user_id
        ]

        data["tasks"] = [
            task for task in data["tasks"]
            if task["project_id"] not in project_ids
        ]

        DataManager.save_data(data)