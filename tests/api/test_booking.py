"""API tests for the restful-booker /booking endpoints."""

import pytest

from clients.booker_client import BookerClient
from clients.booking_data import booking_payload

pytestmark = pytest.mark.api


def test_health_check(booker: BookerClient) -> None:
    response = booker.ping()

    assert response.status_code == 201


@pytest.mark.parametrize(
    "overrides",
    [
        {},
        {"totalprice": 0, "depositpaid": False},
        {"additionalneeds": "Late checkout"},
    ],
    ids=["default-booking", "zero-price-no-deposit", "other-needs"],
)
def test_created_booking_can_be_read_back(
    booker: BookerClient, created_bookings: list[int], overrides: dict
) -> None:
    payload = booking_payload(**overrides)

    create_response = booker.create_booking(payload)
    assert create_response.status_code == 200
    body = create_response.json()
    created_bookings.append(body["bookingid"])
    assert body["booking"] == payload

    get_response = booker.get_booking(body["bookingid"])
    assert get_response.status_code == 200
    assert get_response.json() == payload


def test_delete_without_token_is_rejected(
    booker: BookerClient, created_bookings: list[int]
) -> None:
    booking_id = booker.create_booking(booking_payload()).json()["bookingid"]
    created_bookings.append(booking_id)

    response = booker.delete_booking(booking_id)

    assert response.status_code == 403
