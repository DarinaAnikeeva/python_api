from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/docs")
    assert response.status_code == 200

def test_list_products():
    response = client.get("/products")
    assert response.status_code == 200
    assert "data" in response.json()

def test_register_user():
    response = client.post("/auth/register", json={
        "email": "test@example.com",
        "password": "testpass123"
    })
    assert response.status_code == 200
    assert "id" in response.json()