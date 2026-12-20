from utilities.helpers import BACKPACK, BIKE_LIGHT


def test_open_cart(cart_page):
    """TC-CART-001"""
    assert cart_page.title() == "Your Cart"


def test_selected_product_in_cart(cart_page):
    """TC-CART-002"""
    assert cart_page.names() == [BACKPACK]


def test_product_price_in_cart(cart_page):
    """TC-CART-003"""
    assert cart_page.prices() == ["$29.99"]


def test_remove_product_from_cart(cart_page):
    """TC-CART-004"""
    cart_page.remove(BACKPACK)
    assert BACKPACK not in cart_page.names()


def test_remove_all_products(inventory_page, cart_page):
    """TC-CART-005"""
    cart_page.continue_shopping()
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.open_cart()

    cart_page.remove(BACKPACK)
    cart_page.remove(BIKE_LIGHT)

    assert cart_page.item_count() == 0
    assert inventory_page.cart_count() == 0


def test_continue_shopping(driver, cart_page):
    """TC-CART-006"""
    cart_page.continue_shopping()
    assert "inventory.html" in driver.current_url


def test_proceed_to_checkout(driver, cart_page):
    """TC-CART-007"""
    cart_page.checkout()
    assert "checkout-step-one.html" in driver.current_url
