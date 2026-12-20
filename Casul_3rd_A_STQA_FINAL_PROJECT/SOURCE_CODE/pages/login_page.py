from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from config.config import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.driver.get(BASE_URL)
        return self

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def error_message(self):
        """Return the error text, or an empty string if none appears."""
        try:
            return self.text_of(self.ERROR_MESSAGE)
        except TimeoutException:
            return ""
