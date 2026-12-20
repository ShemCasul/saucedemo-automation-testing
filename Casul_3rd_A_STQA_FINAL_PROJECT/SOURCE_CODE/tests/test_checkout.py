import pytest


@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        ("", "Cruz", "1000", "First Name is required"),   # TC-CHK-002
        ("Juan", "", "1000", "Last Name is required"),    # TC-CHK-003
        ("Juan", "Cruz", "", "Postal Code is required"),  # TC-CHK-004
        ("", "", "", "First Name is required"),           # TC-CHK-005
    ],
    ids=["empty_first_name", "empty_last_name", "empty_postal_code", "all_empty"],
)
def test_missing_information(driver, checkout_page, first, last, postal, expected_error):
    checkout_page.submit_information(first, last, postal)
    assert expected_error in checkout_page.error_message()
    assert "checkout-step-one.html" in driver.current_url


@pytest.mark.parametrize(
    "first, last, postal",
    [
        ("Juan", "Cruz", "1000"),              # TC-CHK-001
        ("Juan", "Cruz", "4027"),              # TC-CHK-006
        ("A", "B", "1"),                       # TC-EXT-012 minimum length
        ("A" * 100, "B" * 100, "1" * 20),      # TC-EXT-013 long input
    ],
    ids=["valid", "numeric_postal", "minimum_length", "long_input"],
)
def test_accepted_information(checkout_page, first, last, postal):
    checkout_page.submit_information(first, last, postal)
    assert checkout_page.wait_for_url("checkout-step-two.html")
