import logging
from urllib.parse import urlsplit

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @staticmethod
    def field(test_id):
        return (By.CSS_SELECTOR, f'[data-test="{test_id}"]')

    def visible(self, test_id):
        return self.wait.until(EC.visibility_of_element_located(self.field(test_id)))

    def click(self, test_id):
        logger.info("Clic en %s", test_id)
        self.wait.until(EC.element_to_be_clickable(self.field(test_id))).click()

    def fill(self, test_id, value):
        self.visible(test_id).send_keys(value)

    def wait_for_path(self, path):
        self.wait.until(lambda driver: urlsplit(driver.current_url).path == path)

    def title(self):
        return self.visible("title").text
