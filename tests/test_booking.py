import pytest

@pytest.mark.smoke
@pytest.mark.parametrize("firstname, totalprice", [
    ("John", 150),
    ("Alice", 200),
])
def test_create_get_update_delete_booking(api_client, auth_headers, firstname, totalprice):
    # ------------------
    # Create Booking
    # ------------------
    create_payload = {
        "firstname": firstname,
        "lastname": "Doe",
        "totalprice": totalprice,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2024-01-01",
            "checkout": "2024-01-05"
        },
        "additionalneeds": "Breakfast"
    }

    create_resp = api_client.post("/booking", json=create_payload)
    assert create_resp.status_code == 200, "Booking creation failed"

    booking_id = create_resp.json().get("bookingid")
    assert booking_id, "bookingid not returned"

    # ------------------
    # Get Booking
    # ------------------
    get_resp = api_client.get(f"/booking/{booking_id}")
    assert get_resp.status_code == 200, "Unable to fetch created booking"

    booking = get_resp.json()
    assert booking["firstname"] == firstname
    assert booking["totalprice"] == totalprice

    # ------------------
    # Update Booking
    # ------------------
    update_payload = {
        **create_payload,
        "firstname": "UpdatedName"
    }

    update_resp = api_client.put(
        f"/booking/{booking_id}",
        headers=auth_headers,
        json=update_payload
    )

    assert update_resp.status_code == 200, "Booking update failed"
    assert update_resp.json()["firstname"] == "UpdatedName"

    # ------------------
    # Delete Booking
    # ------------------
    delete_resp = api_client.delete(
        f"/booking/{booking_id}",
        headers=auth_headers
    )

    assert delete_resp.status_code == 201, "Booking deletion failed"

    # Verify deletion
    get_deleted = api_client.get(f"/booking/{booking_id}")
    assert get_deleted.status_code == 404, "Deleted booking still exists"
