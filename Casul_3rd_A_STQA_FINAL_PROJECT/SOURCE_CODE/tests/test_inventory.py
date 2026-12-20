import pytest

from utilities.helpers import BACKPACK, BIKE_LIGHT


def test_inventory_page_loads(inventory_page):
    """TC-PROD-001"""
    assert inventory_page.title() == "Products"


def test_product_count(inventory_page):
    """TC-PROD-002"""
    assert inventory_page.item_count() == 6


def test_product_names_visible(inventory_page):
    """TC-PROD-003"""
    names = inventory_page.names()
    assert len(names) == 6
    assert all(names)


def test_product_prices_displayed(inventory_page):
    """TC-PROD-004"""
    prices = inventory_page.prices()
    assert len(prices) == 6
    assert all(price > 0 for price in prices)


def test_add_one_product(inventory_page):
    """TC-PROD-005"""
    inventory_page.add_to_cart(BACKPACK)
    assert inventory_page.cart_count() == 1


def test_add_multiple_products(inventory_page):
    """TC-PROD-006"""
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    assert inventory_page.cart_count() == 2


def test_remove_product_from_inventory(inventory_page):
    """TC-PROD-007"""
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.remove_from_cart(BACKPACK)
    assert inventory_page.cart_count() == 1
    assert inventory_page.button_text(BACKPACK) == "Add to cart"


@pytest.mark.parametrize(
    "option, values, reverse",
    [
        ("az", "names", False),   # TC-PROD-008
        ("za", "names", True),    # TC-PROD-009
        ("lohi", "prices", False),  # TC-PROD-010
        ("hilo", "prices", True),   # TC-PROD-011
    ],
    ids=["name_a_to_z", "name_z_to_a", "price_low_to_high", "price_high_to_low"],
)
def test_sorting(inventory_page, option, values, reverse):
    inventory_page.sort_by(option)
    actual = getattr(inventory_page, values)()
    assert actual == sorted(actual, reverse=reverse)
