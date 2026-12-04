import json
from pathlib import Path

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import (
    CheckoutCompletePage,
    CheckoutInformationPage,
    CheckoutOverviewPage,
)
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "saucedemo.json"
DATA = json.loads(DATA_PATH.read_text(encoding="utf-8"))

pytestmark = pytest.mark.ui


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


@pytest.fixture
def inventory(login_page, driver):
    login_page.submit(**DATA["valid_login"])
    page = InventoryPage(driver)
    page.wait_for_path("/inventory.html")
    return page


def test_login_exitoso(inventory, driver):
    assert driver.title == "Swag Labs"
    assert inventory.title() == "Products"


@pytest.mark.parametrize("case", DATA["invalid_logins"], ids=lambda case: case["id"])
def test_login_rechazado(login_page, case):
    login_page.submit(case["username"], case["password"])

    assert case["message"] in login_page.error_message()
    login_page.wait_for_path("/")


def test_catalogo(inventory):
    assert inventory.title() == "Products"
    products = inventory.products()
    assert products, "El catalogo debe mostrar al menos un producto"
    assert inventory.catalog_controls_visible()
    name, price = inventory.product_details(products[0])
    assert name
    assert price.startswith("$")


def test_agregar_producto_al_carrito(inventory, driver):
    product = DATA["product"]
    inventory.add_product(product["slug"])

    assert inventory.cart_count() == "1"
    inventory.open_cart()
    assert CartPage(driver).product_names() == [product["name"]]


def test_checkout_exitoso(inventory, driver):
    product = DATA["product"]
    inventory.add_product(product["slug"])
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.product_names() == [product["name"]]
    cart.start_checkout()
    CheckoutInformationPage(driver).continue_with(**DATA["checkout"])

    overview = CheckoutOverviewPage(driver)
    assert overview.product_name() == product["name"]
    assert overview.subtotal().startswith("Item total: $")
    overview.finish()

    assert CheckoutCompletePage(driver).confirmation() == "Thank you for your order!"
