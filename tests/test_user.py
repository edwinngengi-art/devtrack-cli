from models.user import User


def test_create_user():
    user = User(1, "Alex")

    assert user.user_id == 1
    assert user.name == "Alex"


def test_user_to_dict():
    user = User(1, "Alex")

    assert user.to_dict() == {
        "id": 1,
        "name": "Alex"
    }