def test_register_treats_sql_injection_as_data(client, registered_user):
    payload = {
        "email": "' OR 1=1 --",
        "password": "StrongPass456"
    }

    response = client.post("/api/auth/register", json=payload)

    assert response.status_code == 201
    assert response.json()["email"] == payload["email"].lower()


def test_login_rejects_sql_injection_in_username(client, registered_user):
    response = client.post("/api/auth/login", data={
        "username": "qa@example.com' OR '1'='1' --",
        "password": registered_user["password"]
    })

    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect email or password"


def test_task_title_treats_sql_injection_as_plain_text(client, auth_headers):
    malicious_title = "Task'); DROP TABLE users; --"

    created = client.post(
        "/api/tasks",
        json={"title": malicious_title},
        headers=auth_headers
    )

    assert created.status_code == 201
    assert created.json()["title"] == malicious_title

    listed = client.get("/api/tasks", headers=auth_headers)

    assert listed.status_code == 200
    assert listed.json()[0]["title"] == malicious_title

    profile = client.get("/api/auth/me", headers=auth_headers)
    assert profile.status_code == 200
