import requests

class BookingClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def create_booking(self, data: dict, headers: dict) -> requests.Response:
        return requests.post(f"{self.base_url}/booking", json=data, headers=headers)

    def delete_booking(self, booking_id: int, headers: dict) -> requests.Response:
        return requests.delete(f"{self.base_url}/booking/{booking_id}", headers=headers)

    def update_booking(self, booking_id: int, data: dict, headers: dict) -> requests.Response:
        return requests.put(f"{self.base_url}/booking/{booking_id}", json=data, headers=headers)

    def create_token(self) -> dict:
        response = requests.post(f"{self.base_url}/auth", json={"username": "admin", "password": "password123"})
        return response.json()

    def get_booking_ids(self, firstname: str = None):
        params = {}
        if firstname:
            params["firstname"] = firstname
        return requests.get(f"{self.base_url}/booking", params=params)
