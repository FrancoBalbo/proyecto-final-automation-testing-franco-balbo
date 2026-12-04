from pages.base_page import BasePage, logger


class LoginPage(BasePage):
    def open(self):
        logger.info("Abriendo SauceDemo")
        self.driver.get("https://www.saucedemo.com/")

    def submit(self, username, password):
        self.fill("username", username)
        self.fill("password", password)
        self.click("login-button")

    def error_message(self):
        return self.visible("error").text
