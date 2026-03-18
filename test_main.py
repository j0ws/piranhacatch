import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_public_profile():
    # Because supabase is None, it hits the mock path
    response = client.get("/public/johndoe")
    assert response.status_code == 200
    data = response.json()
    assert "branding" in data
    assert "content" in data
    assert data["content"]["title"] == "Profile for johndoe"

def test_admin_dashboard_no_auth():
    # Missing auth header should fail
    response = client.get("/admin/dashboard")
    assert response.status_code == 401

def test_admin_dashboard_with_mock_auth():
    # Provided Bearer token should pass mock auth
    response = client.get("/admin/dashboard", headers={"Authorization": "Bearer fake-token"})
    assert response.status_code == 200
    data = response.json()
    assert "profile" in data
    assert "appointments" in data

def test_update_admin_profile_success():
    payload = {
        "tenant_id": "mock-tenant-id",
        "slug": "johndoe",
        "branding": {
            "primary_color": "#ff0000",
            "secondary_color": "#00ff00",
            "logo_url": "https://example.com/logo.png"
        },
        "content": {
            "title": "My New Title",
            "description": "My New Description",
            "links": [
                {"title": "My Blog", "url": "https://blog.example.com"}
            ]
        }
    }
    response = client.post("/admin/dashboard", headers={"Authorization": "Bearer fake-token"}, json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "Profile updated (mock)" in data["message"]
    assert data["data"]["content"]["title"] == "My New Title"

def test_update_admin_profile_forbidden():
    payload = {
        "tenant_id": "wrong-tenant-id",
        "slug": "johndoe",
        "branding": {
            "primary_color": "#ff0000",
            "secondary_color": "#00ff00",
            "logo_url": "https://example.com/logo.png"
        },
        "content": {
            "title": "My New Title",
            "description": "My New Description",
            "links": [
                {"title": "My Blog", "url": "https://blog.example.com"}
            ]
        }
    }
    response = client.post("/admin/dashboard", headers={"Authorization": "Bearer fake-token"}, json=payload)
    assert response.status_code == 403
