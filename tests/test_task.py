from models.task import Task


def test_create_task():
    task = Task(
        1,
        "Build Login Page",
        1
    )

    assert task.task_id == 1
    assert task.title == "Build Login Page"
    assert task.project_id == 1


def test_complete_task():
    task = Task(
        1,
        "Build Login Page",
        1
    )

    task.mark_complete()

    assert task.completed is True


def test_task_to_dict():
    task = Task(
        1,
        "Build Login Page",
        1
    )

    assert task.to_dict() == {
        "id": 1,
        "title": "Build Login Page",
        "project_id": 1,
        "completed": False
    }