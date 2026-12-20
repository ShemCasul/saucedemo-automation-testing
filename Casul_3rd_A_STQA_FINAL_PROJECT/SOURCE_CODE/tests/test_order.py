"""Checkout overview and order completion."""
import pytest

from utilities.helpers import BACKPACK, TAX_RATE


def test_overview_item_list(overview_page):
    """TC-OVR-001"""
    assert overview_page.item_names() == [BACKPACK]


def test_item_total(overview_page):
    """TC-OVR-002"""
    assert overview_page.subtotal() == pytest.approx(29.99)


def test_tax_calculation(overview_page):
    """TC-OVR-003"""
    assert overview_page.tax() == pytest.approx(round(overview_page.subtotal() * TAX_RATE, 2))


def test_final_total(overview_page):
    """TC-OVR-004"""
    expected = overview_page.subtotal() + overview_page.tax()
    assert overview_page.total() == pytest.approx(expected)


def test_cancel_overview(overview_page):
    """TC-OVR-005"""
    overview_page.cancel()
    assert overview_page.wait_for_url("inventory.html")


def test_finish_order(driver, overview_page):
    """TC-OVR-006"""
    overview_page.finish()
    assert "checkout-complete.html" in driver.current_url


def test_confirmation_page(complete_page):
    """TC-ORD-001"""
    assert complete_page.title() == "Checkout: Complete!"


def test_success_message(complete_page):
    """TC-ORD-002"""
    assert complete_page.success_message() == "Thank you for your order!"


def test_back_home(complete_page):
    """TC-ORD-003"""
    complete_page.back_home()
    assert complete_page.wait_for_url("inventory.html")
