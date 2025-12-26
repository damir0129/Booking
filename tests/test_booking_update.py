def test_update_booking(
        booking_client,
        created_booking,
        auth_token,
        headers
):
    booking_id = created_booking["bookingid"]

    updated_payload = {
        "firstname": "Updated",
        "lastname": "User",
        "totalprice": 2000,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-02-01",
            "checkout": "2026-02-10"
        },
        "additionalneeds": "Dinner"
    }

    headers["Cookie"] = f"token={auth_token}"

    response = booking_client.update_booking(
        booking_id=booking_id,
        data=updated_payload,
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["firstname"] == "Updated"
    assert response.json()["lastname"] == "User"
