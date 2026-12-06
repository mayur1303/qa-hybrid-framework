from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    MENU_BTN = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def title(self):
        return self.text_of(self.TITLE)

    def item_count(self):
        self.wait.until(lambda d: len(d.find_elements(*self.ITEMS)) > 0)
        return len(self.driver.find_elements(*self.ITEMS))

    @staticmethod
    def _slug(product_name):
        return product_name.lower().replace(" ", "-")

    def add_to_cart(self, product_name):
        self.click((By.ID, f"add-to-cart-{self._slug(product_name)}"))

    def remove_from_cart(self, product_name):
        self.click((By.ID, f"remove-{self._slug(product_name)}"))

    def cart_count(self):
        if self.driver.find_elements(*self.CART_BADGE):
            return int(self.text_of(self.CART_BADGE))
        return 0

    def open_cart(self):
        self.click(self.CART_LINK)

    def cart_item_names(self):
        return self.texts_of(self.CART_ITEM_NAMES)

    def sort_by(self, visible_text):
        Select(self.driver.find_element(*self.SORT_DROPDOWN)).select_by_visible_text(visible_text)

    def item_names(self):
        return self.texts_of(self.ITEM_NAMES)

    def item_prices(self):
        return [float(p.replace("$", "")) for p in self.texts_of(self.ITEM_PRICES)]

    def logout(self):
        self.click(self.MENU_BTN)
        self.click(self.LOGOUT_LINK)
