def test_server_crud(client, auth_headers):
    create_response = client.post(
        "/api/v1/servers",
        headers=auth_headers,
        json={
            "name": "demo-linux-server",
            "host": "10.0.1.15",
            "port": 22,
            "username": "ec2-user",
            "environment": "development",
        },
    )
    assert create_response.status_code == 201
    server_id = create_response.get_json()["id"]

    get_response = client.get(
        f"/api/v1/servers/{server_id}",
        headers=auth_headers,
    )
    assert get_response.status_code == 200

    update_response = client.put(
        f"/api/v1/servers/{server_id}",
        headers=auth_headers,
        json={"description": "Updated test server"},
    )
    assert update_response.status_code == 200
    assert update_response.get_json()["description"] == "Updated test server"
