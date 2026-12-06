import requests

from config import config


class BookingClient:
    """Thin wrapper around the Restful-Booker API."""

    def __init__(self, base_url=config.API_BASE_URL, timeout=15):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json",
                                     "Accept": "application/json"})

    def get_token(self, username, password):
        return self.session.post(f"{self.base_url}/auth",
                                 json={"username": username, "password": password},
                                 timeout=self.timeout)

    def create_booking(self, payload):
        return self.session.post(f"{self.base_url}/booking", json=payload, timeout=self.timeout)

    def get_booking(self, booking_id):
        return self.session.get(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)

    def get_booking_ids(self, **params):
        return self.session.get(f"{self.base_url}/booking", params=params, timeout=self.timeout)

    def update_booking(self, booking_id, payload, token):
        return self.session.put(f"{self.base_url}/booking/{booking_id}", json=payload,
                                headers={"Cookie": f"token={token}"}, timeout=self.timeout)

    def partial_update_booking(self, booking_id, payload, token):
        return self.session.patch(f"{self.base_url}/booking/{booking_id}", json=payload,
                                  headers={"Cookie": f"token={token}"}, timeout=self.timeout)

    def delete_booking(self, booking_id, token):
        return self.session.delete(f"{self.base_url}/booking/{booking_id}",
                                   headers={"Cookie": f"token={token}"}, timeout=self.timeout)
