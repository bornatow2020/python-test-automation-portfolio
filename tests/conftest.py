"""Shared fixtures for all tests.

Base URLs can be overridden with environment variables, e.g. to point the
suite at a local copy of the demo apps.
"""

import os

import pytest


@pytest.fixture(scope="session")
def ui_base_url() -> str:
    """Base URL of the web app under test (Sauce Labs demo shop)."""
    return os.getenv("UI_BASE_URL", "https://www.saucedemo.com")


@pytest.fixture(scope="session")
def api_base_url() -> str:
    """Base URL of the REST API under test (restful-booker)."""
    return os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com")
