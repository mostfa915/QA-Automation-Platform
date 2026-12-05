def test_register_never_returns_password_or_hash(client):
    password = "StrongPass123"

    response = client.post("/api/auth/register", json={
        "email": "secure@example.com",
        "password": password
    })

    assert response.status_code == 201
    data = response.json()

    assert "password" not in data
    assert "password_hash" not in data
    assert password not in response.text


def test_login_error_does_not_reveal_user_existence(client, registered_user):
    unknown_user = client.post("/api/auth/login", data={
        "username": "unknown@example.com",
        "password": "WrongPass123"
    })
    wrong_password = client.post("/api/auth/login", data={
        "username": registered_user["email"],
        "password": "WrongPass123"
    })

    assert unknown_user.status_code == 401
    assert wrong_password.status_code == 401
    assert unknown_user.json() == wrong_password.json()


def test_profile_never_returns_password_hash(client, auth_headers):
    response = client.get("/api/auth/me", headers=auth_headers)

    assert response.status_code == 200
    assert "password" not in response.json()
    assert "password_hash" not in response.json()


def test_invalid_token_error_does_not_expose_internal_details(client):
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": "Bearer invalid.token.value"}
    )

    assert response.status_code == 401
    assert "Traceback" not in response.text
    assert "SECRET_KEY" not in response.text
    assert "password_hash" not in response.text


def test_not_found_error_does_not_expose_database_details(client, auth_headers):
    response = client.delete("/api/tasks/999999", headers=auth_headers)

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}
    assert "Traceback" not in response.text
    assert "sqlite" not in response.text.lower()
