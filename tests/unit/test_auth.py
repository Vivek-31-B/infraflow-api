def test_register_and_login(client):
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "new.user@example.com",
            "full_name": "New User",
            "password": "StrongPassword123!",
        },
    )
    assert register_response.status_code == 201

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "new.user@example.com",
            "password": "StrongPassword123!",
        },
    )
    assert login_response.status_code == 200
    assert "access_token" in login_response.get_json()
