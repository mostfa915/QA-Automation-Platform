import os
os.environ.setdefault("SECRET_KEY", "qa-test-only-secret-key-not-for-production")

import pytest
from fastapi.testclient import TestClient
import app.main as main


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DB_PATH", tmp_path / "test.db")
    main.init_db()
    with TestClient(main.app) as test_client:
        yield test_client


@pytest.fixture()
def registered_user(client):
    response = client.post("/api/auth/register", json={
        "email": "qa@example.com", "password": "StrongPass123"
    })
    assert response.status_code == 201
    return {"email": "qa@example.com", "password": "StrongPass123"}


@pytest.fixture()
def auth_headers(client, registered_user):
    response = client.post("/api/auth/login", data={
        "username": registered_user["email"], "password": registered_user["password"]
    })
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}
