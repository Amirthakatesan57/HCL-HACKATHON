from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user():
    response = client.post("/api/v1/auth/register", json={
        "email": "test@example.com",
        "password": "testpass",
        "role": "patient",
        "full_name": "Test User"
    })
    assert response.status_code == 200

def test_login_user():
    response = client.post("/api/v1/auth/login", json={
        "email": "test@example.com",
        "password": "testpass"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()