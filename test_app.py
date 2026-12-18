
import pytest
from app import app, tasks


@pytest.fixture
def client():
    app.config["TESTING"] = True
    tasks.clear()

    with app.test_client() as client:
        yield client

    tasks.clear()


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"My Smart To-Do List" in response.data


def test_add_task(client):
    response = client.post(
        "/add",
        data={"task": "Complete DevOps project"}
    )

    assert response.status_code == 302
    assert any(
        task["name"] == "Complete DevOps project"
        for task in tasks
    )


def test_empty_task(client):
    client.post("/add", data={"task": ""})
    assert len(tasks) == 0


def test_complete_task(client):
    client.post(
        "/add",
        data={"task": "Complete DevOps project"}
    )

    task_id = tasks[0]["id"]
    response = client.post(f"/complete/{task_id}")

    assert response.status_code == 302
    assert tasks[0]["completed"] is True


def test_delete_task(client):
    client.post(
        "/add",
        data={"task": "Complete DevOps project"}
    )

    task_id = tasks[0]["id"]
    response = client.post(f"/delete/{task_id}")

    assert response.status_code == 302
    assert len(tasks) == 0


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.data == b"OK"
