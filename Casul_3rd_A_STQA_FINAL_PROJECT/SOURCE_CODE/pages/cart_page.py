from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "cart_item")
    NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    QUANTITIES = (By.CLASS_NAME, "cart_quantity")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def title(self):
        return self.text_of(self.TITLE)

    def item_count(self):
        return self.count(self.ITEMS)

    def names(self):
        return [element.text for element in self.driver.find_elements(*self.NAMES)]

    def prices(self):
        return [element.text for element in self.driver.find_elements(*self.PRICES)]

    def quantities(self):
        return [element.text for element in self.find_all(self.QUANTITIES)]

    def remove(self, product):
        self.click((By.XPATH, f"//div[@class='cart_item'][.//div[text()='{product}']]//button"))

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def checkout(self):
        self.click(self.CHECKOUT)
        self.wait_for_url("checkout-step-one.html")
