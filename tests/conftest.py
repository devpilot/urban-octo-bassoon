import pytest
from client.api_client import APIClient

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture(scope="session")
def api_client():
    return APIClient(base_url=BASE_URL)


@pytest.fixture(scope="session")
def auth_token(api_client):
    payload = {
        "username": "admin",
        "password": "password123"
    }

    response = api_client.post("/auth", json=payload)

    assert response.status_code == 200, "Auth token generation failed"
    token = response.json().get("token")
    assert token, "Token not present in auth response"

    return token


@pytest.fixture
def auth_headers(auth_token):
    return {
        "Content-Type": "application/json",
        "Cookie": f"token={auth_token}"
    }
