def test_register_user_success(client):
    response = client.post("/api/auth/register", json={
        "email": "new@example.com", "password": "StrongPass123"
    })
    assert response.status_code == 201
    assert response.json()["email"] == "new@example.com"
    assert "password" not in response.json()


def test_register_duplicate_email_returns_conflict(client, registered_user):
    response = client.post("/api/auth/register", json={
        "email": registered_user["email"], "password": "AnotherPass123"
    })
    assert response.status_code == 409


def test_register_short_password_is_rejected(client):
    response = client.post("/api/auth/register", json={
        "email": "short@example.com", "password": "123"
    })
    assert response.status_code == 422


def test_login_success(client, registered_user):
    response = client.post("/api/auth/login", data={
        "username": registered_user["email"], "password": registered_user["password"]
    })
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


def test_login_wrong_password_returns_401(client, registered_user):
    response = client.post("/api/auth/login", data={
        "username": registered_user["email"], "password": "WrongPass123"
    })
    assert response.status_code == 401


def test_profile_requires_authentication(client):
    response = client.get("/api/auth/me")
    assert response.status_code == 401


def test_profile_returns_authenticated_user(client, auth_headers):
    response = client.get("/api/auth/me", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["email"] == "qa@example.com"


def test_list_tasks_requires_authentication(client):
    response = client.get("/api/tasks")
    assert response.status_code == 401


def test_create_task_requires_authentication(client):
    response = client.post("/api/tasks", json={"title": "Unauthorized task"})
    assert response.status_code == 401


def test_delete_task_requires_authentication(client):
    response = client.delete("/api/tasks/1")
    assert response.status_code == 401
