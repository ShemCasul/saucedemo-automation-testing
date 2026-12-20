# SauceDemo Automated Testing Project

**Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application**

| | |
|---|---|
| Student | Sheila Mae G. Casul |
| Year / Section | 3rd Year - A |
| Course | IT-TESTQUA31 (Testing and Quality Assurance) |
| Instructor | Mr. Joie Velasco |
| GitHub repository | (add your repository link here) |

## 1. Project Description
This project tests the SauceDemo e-commerce website (https://www.saucedemo.com/) with an automated framework written in Python. It uses Pytest as the test runner, Selenium WebDriver to control the browser, and the Page Object Model (POM) to keep page locators and actions separate from the tests.

## 2. Tools Used
| Tool | Purpose |
|---|---|
| Python 3.9+ | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test runner and fixtures |
| pytest-html | HTML test report |
| Google Chrome | Main test browser (Firefox is optional) |

## 3. Scope - what is tested
| Module | Test file | Tests |
|---|---|---|
| Login | tests/test_login.py | 7 |
| Inventory (products, sorting) | tests/test_inventory.py | 11 |
| Cart | tests/test_cart.py | 7 |
| Checkout information | tests/test_checkout.py | 8 |
| Order overview and completion | tests/test_order.py | 9 |
| Logout | tests/test_logout.py | 2 |
| Additional scenarios | tests/test_additional.py | 6 |
| **Total** | | **50** |

## 4. Result of the final run (2026-12-13)
50 automated tests: **50 passed, 0 failed, 0 skipped**.
Pass rate = Passed / Executed x 100 = 50 / 50 x 100 = **100%**.
No application defects were confirmed with `standard_user`. Behavior of the special accounts is recorded as observations in the bug report.

## 5. Folder Contents
| Folder / file | Contents |
|---|---|
| `SOURCE_CODE/` | Selenium + Pytest framework (pages, tests, config, utilities, conftest.py, requirements.txt) |
| `DOCUMENTATION/` | Project description, SRS, test plan, test scenarios, user manual, technical documentation |
| `TEST_CASES/` | 05_Test_Cases.docx - the 50 documented test cases |
| `TEST_REPORTS/` | HTML report, test execution report, test summary report |
| `SCREENSHOTS/` | One screenshot of each automated test |
| `BUG_REPORTS/` | 08_Bug_Report.docx - script failure, special-account observations, confirmed defects |
| `PRESENTATION/` | 12_Presentation.pptx |
| `README.md` | This file |

## 6. Framework Structure
```
SOURCE_CODE/
|-- config/        config.py (URL, login, timeout), student.py
|-- pages/         base_page.py, login_page.py, inventory_page.py,
|                  cart_page.py, checkout_page.py, overview_page.py
|-- tests/         test_login.py, test_inventory.py, test_cart.py,
|                  test_checkout.py, test_order.py, test_logout.py,
|                  test_additional.py
|-- utilities/     helpers.py (test data, screenshots)
|-- screenshots/   screenshots created by each run
|-- reports/       test_report.html created by each run
|-- conftest.py    browser setup, fixtures, screenshot hook
|-- pytest.ini     Pytest settings and HTML report options
`-- requirements.txt
```

## 7. How to Run
Requires Python 3.9 or newer and Google Chrome (Selenium downloads the driver automatically).

```
cd SOURCE_CODE
python -m pip install -r requirements.txt
python -m pytest
```

Other options:
```
python -m pytest tests/test_login.py      # one module
python -m pytest --browser firefox        # run in Firefox
python -m pytest --no-evidence            # skip screenshots of passed tests
```
Set `HEADLESS=1` to run without opening a browser window.

## 8. Outputs of a Run
- `SOURCE_CODE/reports/test_report.html` - HTML report. Open it from the extracted folder with Chrome, Firefox or Edge (do not open it from inside the ZIP).
- `SOURCE_CODE/screenshots/` - one full-page screenshot per test, named `PASS_<test name>.png` or `FAIL_<test name>.png`. When the project is inside the submission folder, the same images are also copied to `SCREENSHOTS/`.

## 9. Notes
- SauceDemo is a demonstration site. The accounts `problem_user`, `error_user`, `performance_glitch_user` and `visual_user` behave unusually on purpose, so their behavior is reported as observations, not automatic defects.
- A failed Selenium test is not always an application bug. The one script failure found (TC-CART-003, stale element) was fixed and retested.
