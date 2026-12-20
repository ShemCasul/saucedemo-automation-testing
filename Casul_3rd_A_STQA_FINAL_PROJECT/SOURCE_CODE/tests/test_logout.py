from config.config import BASE_URL
from pages.login_page import LoginPage


def test_logout(driver, inventory_page):
    """TC-ORD-004"""
    inventory_page.logout()
    assert LoginPage(driver).find(LoginPage.LOGIN_BUTTON).is_displayed()


def test_inventory_blocked_after_logout(driver, inventory_page):
    """TC-ORD-005"""
    inventory_page.logout()
    login = LoginPage(driver)
    login.find(LoginPage.LOGIN_BUTTON)

    driver.get(BASE_URL + "inventory.html")

    assert "You can only access '/inventory.html' when you are logged in" in login.error_message()
