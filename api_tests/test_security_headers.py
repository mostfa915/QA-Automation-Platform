def test_security_headers_are_present(client):
    response = client.get("/")

    assert response.status_code == 200
    csp = response.headers["content-security-policy"]
    assert "default-src 'self'" in csp
    assert "script-src 'self'" in csp
    assert "style-src 'self'" in csp
    assert "unsafe-inline" not in csp
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["x-content-type-options"] == "nosniff"
    assert "camera=()" in response.headers["permissions-policy"]
    assert response.headers["cross-origin-opener-policy"] == "same-origin"
    assert response.headers["cross-origin-resource-policy"] == "same-origin"
    assert response.headers["cross-origin-embedder-policy"] == "require-corp"
    assert response.headers["referrer-policy"] == "strict-origin-when-cross-origin"
    assert response.headers["cache-control"] == "no-store"


def test_registration_form_uses_post(client):
    response = client.get("/")

    assert '<form id="register" method="post">' in response.text
    assert '<script src="/static/register.js" defer></script>' in response.text


def test_registration_javascript_is_served(client):
    response = client.get("/static/register.js")

    assert response.status_code == 200
    assert "api/auth/register" in response.text
    assert "credentials: 'omit'" in response.text

def test_redoc_page_is_generated_with_security_headers(client):
    response = client.get("/redoc")

    assert response.status_code == 200
    assert "redoc.standalone.js" in response.text
    assert "script-src" in response.headers["content-security-policy"]
    assert "https://cdn.jsdelivr.net" in response.headers["content-security-policy"]


def test_docs_use_documentation_specific_csp(client):
    response = client.get("/docs")

    assert response.status_code == 200
    csp = response.headers["content-security-policy"]

    assert "unsafe-inline" in csp
    assert "https://cdn.jsdelivr.net" in csp
    assert "https://fonts.googleapis.com" in csp
    assert response.headers["x-frame-options"] == "DENY"
