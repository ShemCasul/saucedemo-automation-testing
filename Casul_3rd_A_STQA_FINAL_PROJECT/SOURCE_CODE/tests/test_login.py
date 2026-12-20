import pytest

from config.config import PASSWORD, USERNAME
from pages.inventory_page import InventoryPage


def test_valid_login(driver, login_page):
    login_page.login(USERNAME, PASSWORD)

    assert InventoryPage(driver).title() == "Products"
    assert "inventory.html" in driver.current_url


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("wrong_user", PASSWORD, "Username and password do not match"),
        (USERNAME, "wrong_password", "Username and password do not match"),
        ("", PASSWORD, "Username is required"),
        (USERNAME, "", "Password is required"),
        ("", "", "Username is required"),
        ("locked_out_user", PASSWORD, "this user has been locked out"),
    ],
    ids=[
        "invalid_username",
        "invalid_password",
        "empty_username",
        "empty_password",
        "empty_both",
        "locked_user",
    ],
)
def test_invalid_login(driver, login_page, username, password, expected_error):
    login_page.login(username, password)

    assert expected_error in login_page.error_message()
    assert "inventory.html" not in driver.current_url
