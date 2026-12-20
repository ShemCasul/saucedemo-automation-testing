from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import TIMEOUT


class BasePage:
    """Common actions shared by all page objects."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator):
        return self.find(locator).text

    def find_all(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def count(self, locator):
        """Count matching elements without waiting (can be zero)."""
        return len(self.driver.find_elements(*locator))

    def wait_for_url(self, part):
        return self.wait.until(EC.url_contains(part))
