import logging
import os
import re
from base64 import b64encode
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.service import Service

logger = logging.getLogger(__name__)
BROWSER = pytest.StashKey()
SCREENSHOTS = Path(__file__).resolve().parent / "reports" / "screenshots"


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Ejecuta Chrome sin ventana")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--incognito")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if request.config.getoption("--headless"):
        options.add_argument("--headless")
    binary = os.getenv("CHROME_BINARY")
    if binary:
        options.binary_location = binary
    driver_path = os.getenv("CHROMEDRIVER")
    service = Service(executable_path=driver_path) if driver_path else Service()
    logger.info("Iniciando Chrome")
    browser = webdriver.Chrome(service=service, options=options)
    request.node.stash[BROWSER] = browser
    try:
        yield browser
    finally:
        del request.node.stash[BROWSER]
        browser.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    browser = item.stash.get(BROWSER, None)
    if not report.failed or report.when not in {"setup", "call"} or browser is None:
        return

    try:
        png = browser.get_screenshot_as_png()
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        test_name = re.sub(r"[^\w-]+", "_", item.name)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        path = SCREENSHOTS / f"{test_name}_{timestamp}.png"
        path.write_bytes(png)
        report.extras = [
            *getattr(report, "extras", []),
            pytest_html.extras.png(b64encode(png).decode("ascii"), name="Captura del fallo"),
        ]
        logger.info("Captura guardada en %s", path)
    except (OSError, WebDriverException):
        logger.exception("No se pudo guardar la captura")
