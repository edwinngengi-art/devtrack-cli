from models.project import Project


def test_create_project():
    project = Project(
        1,
        "School Portal",
        1
    )

    assert project.project_id == 1
    assert project.title == "School Portal"
    assert project.owner_id == 1


def test_project_to_dict():
    project = Project(
        1,
        "School Portal",
        1
    )

    assert project.to_dict() == {
        "id": 1,
        "title": "School Portal",
        "owner_id": 1
    }