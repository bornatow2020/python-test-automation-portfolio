"""Page object for the saucedemo.com login page."""

from playwright.sync_api import Page


class LoginPage:
    """Wraps the locators and actions of the login page."""

    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    def open(self) -> "LoginPage":
        self.page.goto(self.base_url)
        return self

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
