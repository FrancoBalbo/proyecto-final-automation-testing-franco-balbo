from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):
    def products(self):
        self.visible("inventory-list")
        return self.driver.find_elements(*self.field("inventory-item"))

    def product_details(self, product):
        name = product.find_element(*self.field("inventory-item-name")).text
        price = product.find_element(*self.field("inventory-item-price")).text
        return name, price

    def catalog_controls_visible(self):
        menu = self.wait.until(EC.visibility_of_element_located((By.ID, "react-burger-menu-btn")))
        return menu.is_displayed() and self.visible("product-sort-container").is_displayed()

    def add_product(self, product_slug):
        self.click(f"add-to-cart-{product_slug}")

    def cart_count(self):
        return self.visible("shopping-cart-badge").text

    def open_cart(self):
        self.click("shopping-cart-link")
