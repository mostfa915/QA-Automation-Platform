def test_create_and_list_task(client, auth_headers):
    created = client.post("/api/tasks", json={"title": "Test API"}, headers=auth_headers)
    assert created.status_code == 201
    assert created.json()["title"] == "Test API"

    listed = client.get("/api/tasks", headers=auth_headers)
    assert listed.status_code == 200
    assert len(listed.json()) == 1
    assert listed.json()[0]["title"] == "Test API"


def test_tasks_require_authentication(client):
    response = client.get("/api/tasks")
    assert response.status_code == 401


def test_create_task_rejects_empty_title(client, auth_headers):
    response = client.post("/api/tasks", json={"title": ""}, headers=auth_headers)
    assert response.status_code == 422


def test_user_cannot_delete_another_users_task(client, auth_headers, registered_user):
    created = client.post("/api/tasks", json={"title": "Owned task"}, headers=auth_headers)
    task_id = created.json()["id"]

    other = client.post("/api/auth/register", json={
        "email": "other@example.com", "password": "OtherPass123"
    })
    assert other.status_code == 201
    login = client.post("/api/auth/login", data={
        "username": "other@example.com", "password": "OtherPass123"
    })
    other_headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

    response = client.delete(f"/api/tasks/{task_id}", headers=other_headers)
    assert response.status_code == 404


def test_user_cannot_list_another_users_tasks(client, auth_headers):
    created = client.post(
        "/api/tasks",
        json={"title": "Private task"},
        headers=auth_headers
    )
    assert created.status_code == 201

    other = client.post("/api/auth/register", json={
        "email": "other@example.com",
        "password": "OtherPass123"
    })
    assert other.status_code == 201

    login = client.post("/api/auth/login", data={
        "username": "other@example.com",
        "password": "OtherPass123"
    })
    assert login.status_code == 200

    other_headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    response = client.get("/api/tasks", headers=other_headers)

    assert response.status_code == 200
    assert response.json() == []
