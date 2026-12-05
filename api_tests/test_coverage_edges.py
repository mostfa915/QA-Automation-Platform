from jose import jwt
import app.main as main


def test_home_page_returns_html(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "QA Automation Demo" in response.text


def test_invalid_token_returns_401(client):
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": "Bearer invalid-token"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid authentication credentials"


def test_token_without_subject_returns_401(client):
    token = jwt.encode(
        {"role": "user"},
        main.SECRET_KEY,
        algorithm=main.ALGORITHM
    )
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 401


def test_token_with_invalid_user_id_returns_401(client):
    token = jwt.encode(
        {"sub": "not-a-number"},
        main.SECRET_KEY,
        algorithm=main.ALGORITHM
    )
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 401


def test_token_for_nonexistent_user_returns_401(client):
    token = main.create_token(999999)
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "User not found"


def test_delete_task_successfully_returns_204(client, auth_headers):
    created = client.post(
        "/api/tasks",
        json={"title": "Task to delete"},
        headers=auth_headers
    )
    assert created.status_code == 201

    response = client.delete(
        f"/api/tasks/{created.json()['id']}",
        headers=auth_headers
    )
    assert response.status_code == 204
