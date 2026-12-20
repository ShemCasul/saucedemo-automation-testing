import os
import webbrowser
from pathlib import Path

import pytest
from selenium import webdriver

from config.config import PASSWORD, USERNAME
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from utilities.helpers import BACKPACK, CUSTOMER, take_screenshot

REPORT = Path(__file__).resolve().parent / "reports" / "test_report.html"


def pytest_addoption(parser):
    parser.addoption("--browser", default="chrome", choices=["chrome", "firefox"])
    parser.addoption("--no-evidence", action="store_true", help="do not screenshot passed tests")


def create_driver(name="chrome"):
    """Start Chrome or Firefox. Set HEADLESS=1 to hide the window."""
    headless = os.getenv("HEADLESS") == "1"
    if name == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        browser = webdriver.Firefox(options=options)
        browser.set_window_size(1366, 900)
        return browser

    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1366,900")
    options.add_argument("--incognito")  # avoids Chrome password pop-ups
    if headless:
        options.add_argument("--headless=new")
    return webdriver.Chrome(options=options)


@pytest.fixture
def driver(request):
    browser = create_driver(request.config.getoption("--browser"))
    yield browser
    browser.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def inventory_page(driver, login_page):
    """A logged-in user on the Products page."""
    login_page.login(USERNAME, PASSWORD)
    page = InventoryPage(driver)
    page.wait_for_url("inventory.html")
    return page


@pytest.fixture
def cart_page(driver, inventory_page):
    """The cart page with one backpack in it."""
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    return CartPage(driver)


@pytest.fixture
def checkout_page(driver, cart_page):
    """The checkout information page."""
    cart_page.checkout()
    return CheckoutPage(driver)


@pytest.fixture
def overview_page(driver, checkout_page):
    checkout_page.submit_information(*CUSTOMER)
    checkout_page.wait_for_url("checkout-step-two.html")
    return OverviewPage(driver)


@pytest.fixture
def complete_page(overview_page):
    overview_page.finish()
    return overview_page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Screenshot every test (failed ones are also added to the HTML report)."""
    outcome = yield
    report = outcome.get_result()
    driver = getattr(item, "funcargs", {}).get("driver")
    if driver is None:
        return

    evidence = report.when == "call" and not item.config.getoption("--no-evidence")
    if not (report.failed or evidence):
        return

    status = "FAIL" if report.failed else "PASS"
    try:
        path = take_screenshot(driver, f"{status}_{item.name}", unique=False)
    except Exception as error:  # a dead browser must not hide the real failure
        print(f"Could not take screenshot: {error}")
        return

    plugin = item.config.pluginmanager.getplugin("html")
    if report.failed and plugin and path.exists():
        extras = getattr(report, "extras", [])
        extras.append(plugin.extras.png(driver.get_screenshot_as_base64()))
        report.extras = extras


def pytest_unconfigure(config):
    """Open the finished HTML report in the default browser."""
    if hasattr(config, "workerinput"):  # skip parallel worker processes
        return
    if os.getenv("HEADLESS") == "1" or not REPORT.exists():
        return
    webbrowser.open(REPORT.as_uri())
