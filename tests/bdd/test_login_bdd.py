"""BDD version of the login tests: Gherkin scenarios in features/login.feature,
step definitions below, browser from pytest-playwright."""

import pytest
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.login_page import LoginPage

pytestmark = [pytest.mark.ui, pytest.mark.bdd]

# Generates one pytest test per scenario in the feature file.
# "the products page is shown" comes from tests/bdd/conftest.py.
scenarios("login.feature")


@given("the login page is open", target_fixture="login_page")
def open_login_page(page: Page, ui_base_url: str) -> LoginPage:
    return LoginPage(page, ui_base_url).open()


@when(parsers.parse('the user logs in as "{username}"'))
def log_in_with_demo_password(
    login_page: LoginPage, demo_password: str, username: str
) -> None:
    login_page.login(username, demo_password)


@when(parsers.parse('the user logs in as "{username}" with password "{password}"'))
def log_in(login_page: LoginPage, username: str, password: str) -> None:
    login_page.login(username, password)


@then(parsers.parse('the error message contains "{error}"'))
def error_message_contains(login_page: LoginPage, error: str) -> None:
    expect(login_page.error_message).to_contain_text(error)