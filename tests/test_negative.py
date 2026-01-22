import pytest

@pytest.mark.negative
def test_get_non_existing_booking(api_client):
    response = api_client.get("/booking/999999999")
    assert response.status_code == 404, "Expected 404 for non-existing booking"


@pytest.mark.negative
def test_update_without_auth(api_client):
    payload = {
        "firstname": "NoAuth",
        "lastname": "User",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2024-01-01",
            "checkout": "2024-01-02"
        }
    }

    response = api_client.put("/booking/1", json=payload)
    assert response.status_code == 403, "Update without auth should be forbidden"


@pytest.mark.negative
def test_delete_invalid_booking(api_client, auth_headers):
    response = api_client.delete("/booking/999999999", headers=auth_headers)
    assert response.status_code in [403, 405], "Unexpected status for invalid delete"
