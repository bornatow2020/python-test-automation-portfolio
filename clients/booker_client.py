"""Thin client for the restful-booker REST API.

API documentation: https://restful-booker.herokuapp.com/apidoc/index.html
The client only sends requests and returns the raw responses, so that the
tests themselves decide what to assert.
"""

from typing import Any

import requests


class BookerClient:
    def __init__(self, base_url: str, timeout: float = 15) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def ping(self) -> requests.Response:
        return self.session.get(self._url("/ping"), timeout=self.timeout)

    def create_token(self, username: str, password: str) -> requests.Response:
        return self.session.post(
            self._url("/auth"),
            json={"username": username, "password": password},
            timeout=self.timeout,
        )

    def create_booking(self, booking: dict[str, Any]) -> requests.Response:
        return self.session.post(
            self._url("/booking"), json=booking, timeout=self.timeout
        )

    def get_booking(self, booking_id: int) -> requests.Response:
        return self.session.get(
            self._url(f"/booking/{booking_id}"), timeout=self.timeout
        )

    def delete_booking(
        self, booking_id: int, token: str | None = None
    ) -> requests.Response:
        headers = {"Cookie": f"token={token}"} if token else {}
        return self.session.delete(
            self._url(f"/booking/{booking_id}"), headers=headers, timeout=self.timeout
        )
