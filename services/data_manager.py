import json
import os


class DataManager:
    FILE_PATH = "data/database.json"

    @classmethod
    def load_data(cls):
        if not os.path.exists(cls.FILE_PATH):
            return {
                "users": [],
                "projects": [],
                "tasks": []
            }

        try:
            with open(cls.FILE_PATH, "r") as file:
                return json.load(file)

        except json.JSONDecodeError:
            return {
                "users": [],
                "projects": [],
                "tasks": []
            }

    @classmethod
    def save_data(cls, data):
        with open(cls.FILE_PATH, "w") as file:
            json.dump(data, file, indent=4)