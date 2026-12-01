import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from Pages.login import LoginPage
from Utilities.test_data import LOGIN_POSITIVE
from Pages.inventory import InventoryPage
from Utilities.products_data import PRODUCTS
from Pages.cart import CartPage
from Pages.checkout import CheckoutPage
from Utilities.checkout_data import CHECKOUT_POSITIVE
from Pages.overview import OverviewPage
from Pages.confirmation import ConfirmationPage
import logging
from datetime import datetime
from pathlib import Path
from pytest_html import extras

SCREENSHOTS_DIR = Path(__file__).parent / "Screenshots"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    driver = item.funcargs.get("driver")
    if driver is None:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    file_name = f"{item.name}_{datetime.now():%Y%m%d_%H%M%S}.png"
    driver.save_screenshot(str(SCREENSHOTS_DIR / file_name))
    logging.getLogger(__name__).error("Screenshot saved: %s", file_name)

    report.extras = getattr(report, "extras", []) + [
        extras.image(driver.get_screenshot_as_base64())
    ]

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        choices=["chrome", "microsoft_edge"],
        help="browser selection",
    )


def apply_common_options(options):
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--headless")
    return options


@pytest.fixture(scope="function")
def driver(request):
    browser_name = request.config.getoption("--browser_name")

    if browser_name == "chrome":
        driver = webdriver.Chrome(options= apply_common_options(ChromeOptions()))
    elif browser_name == "microsoft_edge":
        driver = webdriver.Edge(options=apply_common_options(EdgeOptions()))
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    yield driver

    driver.quit()

@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()

    return page

@pytest.fixture
def inventory_page(login_page,driver):
    login_page.login(LOGIN_POSITIVE[0]["username"],LOGIN_POSITIVE[0]["password"])
    login_page.wait_for_url("inventory")
    page = InventoryPage(driver)
    page.get_title()
    return page

@pytest.fixture
def checkout_page(inventory_page,driver):
    inventory_page.add_to_cart(PRODUCTS[0]["name"])
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.wait_until_loaded()
    cart_page.checkout()
    cart_page.wait_for_url("checkout-step-one")
    return CheckoutPage(driver)

@pytest.fixture
def overview_page(checkout_page,driver):
    checkout_page.checkout(CHECKOUT_POSITIVE[0]["name"],CHECKOUT_POSITIVE[0]["last-name"],CHECKOUT_POSITIVE[0]["postal-code"])
    page = OverviewPage(driver)
    page.wait_until_loaded()
    return page

@pytest.fixture
def confirmation_page(overview_page,driver):
    overview_page.finish()
    overview_page.wait_for_url("checkout-complete")
    page = ConfirmationPage(driver)
    page.wait_until_loaded()
    return page

@pytest.fixture
def logged_out(inventory_page,driver):
    inventory_page.logout()
    page = LoginPage(driver)
    page.wait_until_loaded()
    return page

