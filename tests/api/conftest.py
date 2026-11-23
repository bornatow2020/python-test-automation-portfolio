"""Fixtures for the API tests."""

import os
from collections.abc import Iterator

import pytest

from clients.booker_client import BookerClient


@pytest.fixture(scope="session")
def booker(api_base_url: str) -> BookerClient:
    return BookerClient(api_base_url)


@pytest.fixture(scope="session")
def auth_token(booker: BookerClient) -> str:
    # Public demo credentials from the restful-booker documentation.
    response = booker.create_token(
        os.getenv("BOOKER_USERNAME", "admin"),
        os.getenv("BOOKER_PASSWORD", "password123"),
    )
    response.raise_for_status()
    return response.json()["token"]


@pytest.fixture
def created_bookings(booker: BookerClient, auth_token: str) -> Iterator[list[int]]:
    """Collect ids of bookings a test creates and delete them afterwards."""
    booking_ids: list[int] = []
    yield booking_ids
    for booking_id in booking_ids:
        booker.delete_booking(booking_id, auth_token)
