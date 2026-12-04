from pages.base_page import BasePage


class CartPage(BasePage):
    def product_names(self):
        self.wait_for_path("/cart.html")
        self.visible("cart-list")
        return [
            item.text
            for item in self.driver.find_elements(*self.field("inventory-item-name"))
        ]

    def start_checkout(self):
        self.click("checkout")
