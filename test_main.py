from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_create_read_and_delete_a_note():
    created = client.post("/notes", json={"title": "Docker", "text": "Learn compose"})
    assert created.status_code == 201
    url = f"/notes/{created.json()['id']}"

    assert client.get(url).json()["title"] == "Docker"
    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404


def test_rejects_an_empty_title():
    assert client.post("/notes", json={"title": ""}).status_code == 422
