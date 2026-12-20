from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    IMAGES = (By.CSS_SELECTOR, "img.inventory_item_img")
    DESCRIPTIONS = (By.CLASS_NAME, "inventory_item_desc")
    SORT = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    DETAIL_NAME = (By.CLASS_NAME, "inventory_details_name")
    DETAIL_PRICE = (By.CLASS_NAME, "inventory_details_price")

    def title(self):
        return self.text_of(self.TITLE)

    def _button_for(self, product):
        return (By.XPATH, f"//div[@class='inventory_item'][.//div[text()='{product}']]//button")

    def add_to_cart(self, product):
        self.click(self._button_for(product))

    def remove_from_cart(self, product):
        self.click(self._button_for(product))

    def button_text(self, product):
        return self.text_of(self._button_for(product))

    def item_count(self):
        return len(self.find_all(self.ITEMS))

    def names(self):
        return [element.text for element in self.find_all(self.NAMES)]

    def prices(self):
        return [float(element.text.replace("$", "")) for element in self.find_all(self.PRICES)]

    def images(self):
        return self.find_all(self.IMAGES)

    def descriptions(self):
        return [element.text for element in self.find_all(self.DESCRIPTIONS)]

    def sort_by(self, value):
        Select(self.find(self.SORT)).select_by_value(value)

    def cart_count(self):
        """Number on the cart badge; 0 when there is no badge."""
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.click(self.CART_LINK)
        self.wait_for_url("cart.html")
        self.find((By.ID, "checkout"))  # wait until the cart page is drawn

    def open_product(self, product):
        self.click((By.XPATH, f"//div[text()='{product}']"))
        self.wait_for_url("inventory-item.html")

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
