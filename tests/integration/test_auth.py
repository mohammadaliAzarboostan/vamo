def test_signup_rejects_a_non_gmail_address(client):
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "owner@yahoo.com", "password": "secretpass", "plan": "counter"},
    )
    assert response.status_code == 400
    assert "جیمیل" in response.json()["detail"]


def test_gmail_signup_then_login(client):
    created = client.post(
        "/api/v1/auth/register",
        json={"email": "owner@gmail.com", "password": "secretpass", "plan": "counter"},
    )
    assert created.status_code == 200
    assert created.json()["plan"] == "counter"

    logged = client.post(
        "/api/v1/auth/login",
        json={"email": "owner@gmail.com", "password": "secretpass"},
    )
    assert logged.status_code == 200
    assert logged.json()["token"]
