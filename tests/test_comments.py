import pytest
from app import create_app, db

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.test_client() as client:
        with app.app_context():
            db.drop_all()
            db.create_all()
        yield client


def test_add_comment(client):
    res = client.post("/tasks/1/comments", json={"content": "Test comment"})
    assert res.status_code == 201


def test_get_comments(client):
    client.post("/tasks/1/comments", json={"content": "Hello"})
    res = client.get("/tasks/1/comments")
    assert len(res.get_json()) == 1


def test_update_comment(client):
    post = client.post("/tasks/1/comments", json={"content": "Old"})
    cid = post.get_json()["id"]

    res = client.put(f"/comments/{cid}", json={"content": "New"})
    assert res.get_json()["content"] == "New"


def test_delete_comment(client):
    post = client.post("/tasks/1/comments", json={"content": "Delete"})
    cid = post.get_json()["id"]

    res = client.delete(f"/comments/{cid}")
    assert res.status_code == 200
