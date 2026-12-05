from datetime import datetime, timedelta, timezone

from jose import jwt


def test_expired_jwt_is_rejected(client, auth_headers):
    expired_token = jwt.encode(
        {
            "sub": "1",
            "exp": datetime.now(timezone.utc) - timedelta(minutes=5)
        },
        "qa-test-only-secret-key-not-for-production",
        algorithm="HS256"
    )

    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {expired_token}"}
    )

    assert response.status_code == 401


def test_tampered_jwt_signature_is_rejected(client, auth_headers):
    token = auth_headers["Authorization"].split(" ")[1]
    tampered_token = token[:-5] + "abcde"

    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {tampered_token}"}
    )

    assert response.status_code == 401


def test_malformed_jwt_is_rejected(client):
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": "Bearer invalid.token.value"}
    )

    assert response.status_code == 401


def test_jwt_without_subject_is_rejected(client):
    token = jwt.encode(
        {"exp": datetime.now(timezone.utc) + timedelta(minutes=5)},
        "qa-test-only-secret-key-not-for-production",
        algorithm="HS256"
    )

    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 401
