def test_read_docs(client):
    response = client.get("/docs")
    assert response.status_code == 200

def test_list_products(client):
    response = client.get("/products")
    assert response.status_code == 200
    assert "data" in response.json()

def test_register_user(client):
    response = client.post("/auth/register", json={
        "email": "test@example.com",
        "password": "testpass123"
    })
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["email"] == "test@example.com"
    assert "task_id" in data