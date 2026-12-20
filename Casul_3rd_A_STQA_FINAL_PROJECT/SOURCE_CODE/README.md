# SauceDemo Automation Project

Automated testing of https://www.saucedemo.com/ using Python, Pytest and Selenium WebDriver (Page Object Model).
50 automated test cases.

## Setup
Requires Python 3.9+ and Google Chrome.

    python -m pip install -r requirements.txt

## Run
    python -m pytest                       # all tests
    python -m pytest tests/test_login.py   # one module
    python -m pytest --browser firefox     # Firefox
    python -m pytest --no-evidence         # no screenshots of passed tests

The HTML report is created at reports/test_report.html.
A full-page screenshot of every test is saved in screenshots/ (PASS_<test>.png / FAIL_<test>.png).
