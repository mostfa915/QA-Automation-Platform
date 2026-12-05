def test_register_rejects_email_too_short(client):
    response = client.post("/api/auth/register", json={
        "email": "a@b",
        "password": "StrongPass123"
    })
    assert response.status_code == 422


def test_register_rejects_email_too_long(client):
    response = client.post("/api/auth/register", json={
        "email": "a" * 121,
        "password": "StrongPass123"
    })
    assert response.status_code == 422


def test_register_rejects_password_too_short(client):
    response = client.post("/api/auth/register", json={
        "email": "short@example.com",
        "password": "1234567"
    })
    assert response.status_code == 422


def test_register_rejects_password_too_long(client):
    response = client.post("/api/auth/register", json={
        "email": "long@example.com",
        "password": "A" * 73
    })
    assert response.status_code == 422


def test_register_rejects_invalid_field_types(client):
    response = client.post("/api/auth/register", json={
        "email": 12345,
        "password": ["StrongPass123"]
    })
    assert response.status_code == 422


def test_create_task_rejects_title_too_long(client, auth_headers):
    response = client.post(
        "/api/tasks",
        json={"title": "A" * 121},
        headers=auth_headers
    )
    assert response.status_code == 422


def test_create_task_rejects_non_string_title(client, auth_headers):
    response = client.post(
        "/api/tasks",
        json={"title": 12345},
        headers=auth_headers
    )
    assert response.status_code == 422
