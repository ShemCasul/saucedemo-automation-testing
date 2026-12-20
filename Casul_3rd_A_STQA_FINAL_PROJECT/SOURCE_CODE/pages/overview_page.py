from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OverviewPage(BasePage):
    """Checkout overview and order confirmation screens."""

    TITLE = (By.CLASS_NAME, "title")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    CANCEL = (By.ID, "cancel")
    FINISH = (By.ID, "finish")
    BACK_HOME = (By.ID, "back-to-products")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def title(self):
        return self.text_of(self.TITLE)

    def item_names(self):
        return [element.text for element in self.find_all(self.ITEM_NAMES)]

    def _amount(self, locator):
        return float(self.text_of(locator).split("$")[1])

    def subtotal(self):
        return self._amount(self.SUBTOTAL)

    def tax(self):
        return self._amount(self.TAX)

    def total(self):
        return self._amount(self.TOTAL)

    def cancel(self):
        self.click(self.CANCEL)

    def finish(self):
        self.click(self.FINISH)
        self.wait_for_url("checkout-complete.html")

    def success_message(self):
        return self.text_of(self.COMPLETE_HEADER)

    def back_home(self):
        self.click(self.BACK_HOME)
