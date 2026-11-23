"""Login tests for saucedemo.com.

The demo users and the password below are public: saucedemo.com shows
them on its own login page.
"""

import re

import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui

PASSWORD = "secret_sauce"


def test_standard_user_can_log_in(page: Page, ui_base_url: str) -> None:
    LoginPage(page, ui_base_url).open().login("standard_user", PASSWORD)

    inventory = InventoryPage(page)
    expect(page).to_have_url(re.compile(re.escape(InventoryPage.URL_PATH) + "$"))
    expect(inventory.title).to_have_text("Products")
    expect(inventory.items.first).to_be_visible()


@pytest.mark.parametrize(
    ("username", "password", "expected_error"),
    [
        ("locked_out_user", PASSWORD, "locked out"),
        ("standard_user", "wrong_password", "do not match"),
        ("", PASSWORD, "Username is required"),
    ],
    ids=["locked-out-user", "wrong-password", "empty-username"],
)
def test_login_shows_error(
    page: Page, ui_base_url: str, username: str, password: str, expected_error: str
) -> None:
    login_page = LoginPage(page, ui_base_url).open()
    login_page.login(username, password)

    expect(login_page.error_message).to_contain_text(expected_error)
