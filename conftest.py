import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from Pages.login import LoginPage
from Utilities.test_data import LOGIN_POSITIVE
from Pages.inventory import InventoryPage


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


