from fastapi.testclient import TestClient

from auth import app

client = TestClient(app)


def test_login_sucesso():
    response = client.post(
        "/login",
        json={"email": "user@example.com", "password": "senha123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_senha_incorreta():
    response = client.post(
        "/login",
        json={"email": "user@example.com", "password": "senha_errada"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Credenciais invalidas"


def test_login_email_incorreto():
    response = client.post(
        "/login",
        json={"email": "outro@example.com", "password": "senha123"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Credenciais invalidas"
