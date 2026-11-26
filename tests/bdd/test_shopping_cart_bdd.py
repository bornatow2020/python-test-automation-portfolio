"""BDD tests for the shopping cart: Gherkin scenarios in features/shopping_cart.feature."""

import re

import pytest
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.cart_page import CartPage

pytestmark = [pytest.mark.ui, pytest.mark.bdd]

scenarios("shopping_cart.feature")


@pytest.fixture
def cart(page: Page) -> CartPage:
    """Cart page object for the current browser page."""
    return CartPage(page)


# The product patterns exclude quotes, so the single- and two-product steps
# can never match each other's text.
@given(parsers.re(r'the user has added "(?P<product>[^"]+)" to the cart'))
@when(parsers.re(r'the user adds "(?P<product>[^"]+)" to the cart'))
def add_product(cart: CartPage, product: str) -> None:
    cart.add_product(product)


@given(
    parsers.re(
        r'the user has added "(?P<first>[^"]+)" and "(?P<second>[^"]+)" to the cart'
    )
)
def add_two_products(cart: CartPage, first: str, second: str) -> None:
    cart.add_product(first)
    cart.add_product(second)


@when(parsers.parse('the user removes "{product}" from the cart'))
def remove_product(cart: CartPage, product: str) -> None:
    cart.remove_product(product)


@given("the user opens the cart")
@when("the user opens the cart")
def open_cart(cart: CartPage) -> None:
    cart.open()


@when("the user continues shopping")
def continue_shopping(cart: CartPage) -> None:
    cart.continue_shopping()


@when("the user proceeds to checkout")
def proceed_to_checkout(cart: CartPage) -> None:
    cart.checkout()


@then(parsers.parse("the cart count shows {count:d}"))
def cart_count_shows(cart: CartPage, count: int) -> None:
    expect(cart.badge).to_have_text(str(count))


@then("the cart count is not shown")
def cart_count_not_shown(cart: CartPage) -> None:
    expect(cart.badge).to_have_count(0)


@then(
    parsers.parse(
        'the cart contains "{product}" with price "{price}" and quantity {qty:d}'
    )
)
def cart_contains_product(cart: CartPage, product: str, price: str, qty: int) -> None:
    expect(cart.row(product)).to_have_count(1)
    expect(cart.price_of(product)).to_have_text(price)
    expect(cart.quantity_of(product)).to_have_text(str(qty))


@then(parsers.parse('the cart contains only "{product}"'))
def cart_contains_only(cart: CartPage, product: str) -> None:
    expect(cart.rows).to_have_count(1)
    expect(cart.row(product)).to_have_count(1)


@then("the checkout information page is shown")
def checkout_information_page_is_shown(cart: CartPage, page: Page) -> None:
    expect(page).to_have_url(re.compile(re.escape(CartPage.CHECKOUT_URL_PATH) + "$"))
    expect(cart.checkout_title).to_have_text("Checkout: Your Information")
