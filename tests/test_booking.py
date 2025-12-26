def test_update_booking(booking_client, created_booking, auth_token, headers):
    booking_id = created_booking["bookingid"]
    updated_payload = {
        "firstname": "Updated",
        "lastname": "User",
        "totalprice": 2000,
        "depositpaid": False,
        "bookingdates": {"checkin": "2026-02-01", "checkout": "2026-02-10"},
        "additionalneeds": "Dinner"
    }
    headers["Cookie"] = f"token={auth_token}"
    response = booking_client.update_booking(booking_id, updated_payload, headers)
    assert response.status_code == 200
    assert response.json()["firstname"] == "Updated"

def test_create_three_bookings_and_check(booking_client, headers):
    from src.constant import BookingData
    firstname = BookingData.FIRSTNAME.value
    booking_ids = []

    for _ in range(3):
        payload = {
            "firstname": firstname,
            "lastname": BookingData.LASTNAME.value,
            "totalprice": 500,
            "depositpaid": True,
            "bookingdates": {"checkin": "2026-03-01", "checkout": "2026-03-10"},
            "additionalneeds": "Breakfast"
        }
        response = booking_client.create_booking(payload, headers)
        booking_ids.append(response.json()["bookingid"])

    response = booking_client.get_booking_ids(firstname=firstname)
    returned_ids = [b["bookingid"] for b in response.json()]

    for booking_id in booking_ids:
        assert booking_id in returned_ids

    # Чистим после теста
    for booking_id in booking_ids:
        booking_client.delete_booking(booking_id, headers)
