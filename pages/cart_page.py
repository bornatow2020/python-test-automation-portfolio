"""Page object for the shopping cart and the cart actions shared with the products page."""

import re

from playwright.sync_api import Locator, Page


class CartPage:
    """Wraps the cart badge, product rows and cart page buttons.

    Product rows share the same markup on the products page and on the cart
    page, so add and remove actions work on both.
    """

    URL_PATH = "/cart.html"
    CHECKOUT_URL_PATH = "/checkout-step-one.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_link = page.locator("[data-test='shopping-cart-link']")
        self.badge = page.locator("[data-test='shopping-cart-badge']")
        self.rows = page.locator("[data-test='inventory-item']")
        self.continue_button = page.get_by_role(
            "button", name="Continue Shopping", exact=True
        )
        self.checkout_button = page.get_by_role("button", name="Checkout", exact=True)
        self.checkout_title = page.locator("[data-test='title']")

    def row(self, product: str) -> Locator:
        """Row of one product, found by its exact name."""
        name = self.page.locator("[data-test='inventory-item-name']").get_by_text(
            product, exact=True
        )
        return self.rows.filter(has=name)

    def price_of(self, product: str) -> Locator:
        return self.row(product).locator("[data-test='inventory-item-price']")

    def quantity_of(self, product: str) -> Locator:
        return self.row(product).locator("[data-test='item-quantity']")

    def add_product(self, product: str) -> None:
        self.row(product).get_by_role("button", name="Add to cart").click()

    def remove_product(self, product: str) -> None:
        self.row(product).get_by_role("button", name="Remove").click()

    def open(self) -> None:
        """Open the cart and wait for it, so the next action does not race the navigation."""
        self.cart_link.click()
        self.page.wait_for_url(re.compile(re.escape(self.URL_PATH) + "$"))

    def continue_shopping(self) -> None:
        self.continue_button.click()

    def checkout(self) -> None:
        self.checkout_button.click()
