from fastapi.testclient import TestClient


def test_login_mauvais_mtp(client: TestClient,admin_user):
    res = client.post("/auth", json={ "email": "admin@test.com","mtp": "mauvais"})
    assert res.status_code == 401
    assert res.json()["detail"] == "Email ou mot de pass incorrect"
    