from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_and_login():
    # Register
    resp = client.post("/api/v1/auth/register", json={
        "email": "test@mvp.com", "password": "Test1234", 
        "role": "patient", "full_name": "Test User"
    })
    assert resp.status_code == 200
    
    # Login
    resp = client.post("/api/v1/auth/login", json={
        "email": "test@mvp.com", "password": "Test1234"
    })
    assert resp.status_code == 200
    assert "access_token" in resp.json()

def test_weak_password():
    resp = client.post("/api/v1/auth/register", json={
        "email": "weak@mvp.com", "password": "123", 
        "role": "patient", "full_name": "Weak User"
    })
    assert resp.status_code == 400