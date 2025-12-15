import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_post():
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["id"] == 1
    assert "title" in json_data

def test_create_post():
    payload = {"title": "hello", "body": "test", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201
    json_data = response.json()
    assert json_data["title"] == "hello"

def test_update_post():
    payload = {"title": "updated", "body": "new text", "userId": 1}
    response = requests.put(f"{BASE_URL}/posts/1", json=payload)
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["title"] == "updated"
