"""Page object for the product list shown after a successful login."""

from playwright.sync_api import Page


class InventoryPage:
    """Wraps the locators of the inventory (products) page."""

    URL_PATH = "/inventory.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".inventory_item")
