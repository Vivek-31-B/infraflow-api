def test_create_job(client, auth_headers):
    server_response = client.post(
        "/api/v1/servers",
        headers=auth_headers,
        json={
            "name": "job-test-server",
            "host": "127.0.0.1",
            "username": "tester",
        },
    )
    server_id = server_response.get_json()["id"]

    job_response = client.post(
        "/api/v1/jobs",
        headers=auth_headers,
        json={
            "server_id": server_id,
            "job_type": "health_check",
            "run_now": False,
        },
    )

    assert job_response.status_code == 201
    assert job_response.get_json()["status"] == "pending"
    assert job_response.get_json()["command"] == "uptime"
