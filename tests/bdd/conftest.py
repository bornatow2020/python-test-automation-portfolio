"""Steps shared by several BDD features."""

import re

import pytest
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, then

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

# Public demo password, shown on the saucedemo.com login page.
DEMO_PASSWORD = "secret_sauce"


@pytest.fixture
def demo_password() -> str:
    """Demo password for step modules; a fixture avoids importing conftest."""
    return DEMO_PASSWORD


def _expect_products_page(page: Page) -> None:
    expect(page).to_have_url(re.compile(re.escape(InventoryPage.URL_PATH) + "$"))
    expect(InventoryPage(page).title).to_have_text("Products")


@given(parsers.parse('the user is logged in as "{username}"'))
def logged_in_as(
    page: Page, ui_base_url: str, demo_password: str, username: str
) -> None:
    """Log in and wait for the products page so later clicks are not lost."""
    LoginPage(page, ui_base_url).open().login(username, demo_password)
    _expect_products_page(page)


@then("the products page is shown")
def products_page_is_shown(page: Page) -> None:
    _expect_products_page(page)
