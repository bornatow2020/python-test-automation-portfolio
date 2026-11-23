"""Builder for booking request bodies."""

from typing import Any


def booking_payload(**overrides: Any) -> dict[str, Any]:
    """Return a valid booking body; any field can be overridden by keyword."""
    booking: dict[str, Any] = {
        "firstname": "Jan",
        "lastname": "Novak",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }
    booking.update(overrides)
    return booking
