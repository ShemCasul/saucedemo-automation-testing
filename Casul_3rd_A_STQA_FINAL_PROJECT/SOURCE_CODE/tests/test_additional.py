"""Extra scenarios beyond the ones listed in the guidelines."""
from config.config import BASE_URL
from utilities.helpers import BACKPACK


def test_product_images_load(driver, inventory_page):
    """TC-EXT-002"""
    images = inventory_page.images()
    assert len(images) == 6
    for image in images:
        inventory_page.wait.until(
            lambda d: d.execute_script("return arguments[0].naturalWidth > 0", image)
        )


def test_cart_kept_after_refresh(driver, cart_page):
    """TC-EXT-005"""
    driver.refresh()
    cart_page.find(cart_page.ITEMS)
    assert cart_page.names() == [BACKPACK]


def test_cart_blocked_without_login(driver, login_page):
    """TC-EXT-008"""
    driver.get(BASE_URL + "cart.html")
    assert "when you are logged in" in login_page.error_message()


def test_cart_quantity(cart_page):
    """TC-EXT-009"""
    assert cart_page.quantities() == ["1"]


def test_product_descriptions(inventory_page):
    """TC-EXT-010"""
    descriptions = inventory_page.descriptions()
    assert len(descriptions) == 6
    assert all(descriptions)


def test_browser_back_from_details(driver, inventory_page):
    """TC-EXT-011"""
    inventory_page.open_product(BACKPACK)
    driver.back()
    assert inventory_page.wait_for_url("inventory.html")
