from pages.base_page import BasePage


class CheckoutInformationPage(BasePage):
    def continue_with(self, first_name, last_name, postal_code):
        self.fill("firstName", first_name)
        self.fill("lastName", last_name)
        self.fill("postalCode", postal_code)
        self.click("continue")


class CheckoutOverviewPage(BasePage):
    def product_name(self):
        return self.visible("inventory-item-name").text

    def subtotal(self):
        return self.visible("subtotal-label").text

    def finish(self):
        self.click("finish")


class CheckoutCompletePage(BasePage):
    def confirmation(self):
        self.wait_for_path("/checkout-complete.html")
        return self.visible("complete-header").text
