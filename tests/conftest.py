import pytest

from app import create_app
from app.extensions import db


class TestConfig:
    TESTING = True
    SECRET_KEY = "test"
    JWT_SECRET_KEY = "test-jwt"
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SSH_CONNECT_TIMEOUT = 1
    SSH_COMMAND_TIMEOUT = 1


@pytest.fixture()
def app():
    app = create_app(TestConfig)

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def auth_headers(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "vivek@example.com",
            "full_name": "Vivek Bashaboina",
            "password": "StrongPassword123!",
        },
    )
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "vivek@example.com", "password": "StrongPassword123!"},
    )
    token = response.get_json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
