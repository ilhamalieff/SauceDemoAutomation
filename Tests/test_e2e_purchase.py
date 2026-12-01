from Pages.cart import CartPage
from Pages.checkout import CheckoutPage
from Pages.confirmation import ConfirmationPage
from Pages.inventory import InventoryPage
from Pages.overview import OverviewPage
from Utilities.checkout_data import CHECKOUT_POSITIVE
from Utilities.products_data import PRODUCTS
from Utilities.test_data import LOGIN_POSITIVE
from Utilities.config import INVENTORY_URL


def test_e2e_purchase_one_product(login_page, driver):
    user = LOGIN_POSITIVE[0]
    customer = CHECKOUT_POSITIVE[0]
    product_name = PRODUCTS[0]["name"]

    login_page.login(user["username"], user["password"])
    login_page.wait_for_url("inventory")

    inventory_page = InventoryPage(driver)
    inventory_page.add_to_cart(product_name)
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.wait_until_loaded()
    cart_page.checkout()
    cart_page.wait_for_url("checkout-step-one")

    checkout_page = CheckoutPage(driver)
    checkout_page.checkout(customer["name"], customer["last-name"], customer["postal-code"])

    overview_page = OverviewPage(driver)
    overview_page.wait_until_loaded()
    assert overview_page.get_product_names() == [product_name]
    overview_page.finish()
    overview_page.wait_for_url("checkout-complete")

    confirmation_page = ConfirmationPage(driver)
    confirmation_page.wait_until_loaded()
    assert confirmation_page.get_confirmation_message() == "Thank you for your order!"

######################### Add E2E-002 multiple products purchase test ###########################

def test_e2e_purchase_multiple_products(login_page,driver):
    user = LOGIN_POSITIVE[0]
    customer = CHECKOUT_POSITIVE[0]
    products = PRODUCTS[:3]
    product_names = [product["name"] for product in products]
    expected_subtotal = round(
        sum(float(product["price"].replace("$", "")) for product in products), 2
    )

    login_page.login(user["username"], user["password"])
    login_page.wait_for_url("inventory")

    inventory_page = InventoryPage(driver)
    for product_name in product_names:
        inventory_page.add_to_cart(product_name)
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.wait_until_loaded()
    assert cart_page.get_product_names() == product_names
    cart_page.checkout()
    cart_page.wait_for_url("checkout-step-one")

    checkout_page = CheckoutPage(driver)
    checkout_page.checkout(customer["name"], customer["last-name"], customer["postal-code"])

    overview_page = OverviewPage(driver)
    overview_page.wait_until_loaded()
    assert overview_page.get_product_names() == product_names
    assert overview_page.get_subtotal() == expected_subtotal
    overview_page.finish()
    overview_page.wait_for_url("checkout-complete")

    confirmation_page = ConfirmationPage(driver)
    confirmation_page.wait_until_loaded()
    assert confirmation_page.get_confirmation_message() == "Thank you for your order!"

########################## Add E2E-003 remove product before checkout test #########################

def test_e2e_remove_product_before_checkout(login_page,driver):
    user = LOGIN_POSITIVE[0]
    customer = CHECKOUT_POSITIVE[0]
    products = PRODUCTS[:3]
    removed_product = products[0]
    remaining_products = products[1:]
    remaining_names = [product["name"] for product in remaining_products]
    expected_subtotal = round(
        sum(float(product["price"].replace("$", "")) for product in remaining_products), 2
    )

    login_page.login(user["username"], user["password"])
    login_page.wait_for_url("inventory")

    inventory_page = InventoryPage(driver)
    for product in products:
        inventory_page.add_to_cart(product["name"])
    assert inventory_page.get_cart_count() == 3
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.wait_until_loaded()
    cart_page.remove_product(removed_product["name"])
    assert cart_page.get_product_names() == remaining_names
    cart_page.checkout()
    cart_page.wait_for_url("checkout-step-one")

    checkout_page = CheckoutPage(driver)
    checkout_page.checkout(customer["name"], customer["last-name"], customer["postal-code"])

    overview_page = OverviewPage(driver)
    overview_page.wait_until_loaded()
    assert overview_page.get_product_names() == remaining_names
    assert overview_page.get_subtotal() == expected_subtotal
    overview_page.finish()
    overview_page.wait_for_url("checkout-complete")

    confirmation_page = ConfirmationPage(driver)
    confirmation_page.wait_until_loaded()
    assert confirmation_page.get_confirmation_message() == "Thank you for your order!"

####################### Add E2E-004 negative checkout validation test #########################

def test_e2e_negative_checkout(login_page,driver):
    user = LOGIN_POSITIVE[0]
    customer = CHECKOUT_POSITIVE[0]
    product_name = PRODUCTS[0]["name"]

    login_page.login(user["username"], user["password"])
    login_page.wait_for_url("inventory")

    inventory_page = InventoryPage(driver)
    inventory_page.add_to_cart(product_name)
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.wait_until_loaded()
    cart_page.checkout()
    cart_page.wait_for_url("checkout-step-one")

    checkout_page = CheckoutPage(driver)
    checkout_page.checkout("","","")
    assert "checkout-step-one" in driver.current_url
    assert checkout_page.get_error_message() == "Error: First Name is required"
    checkout_page.checkout(customer["name"], customer["last-name"], customer["postal-code"])

    overview_page = OverviewPage(driver)
    overview_page.wait_until_loaded()

    overview_page.finish()
    overview_page.wait_for_url("checkout-complete")

    confirmation_page = ConfirmationPage(driver)
    confirmation_page.wait_until_loaded()
    assert confirmation_page.get_confirmation_message() == "Thank you for your order!"

####################### Add E2E-005 logout and session validation test #########################

def test_e2e_logout_and_session_validation(login_page,driver):
    user = LOGIN_POSITIVE[0]

    login_page.login(user["username"],user["password"])
    login_page.wait_for_url("inventory")

    inventory_page = InventoryPage(driver)
    assert inventory_page.get_title() == "Products"
    inventory_page.logout()

    login_page.wait_until_loaded()
    assert "inventory" not in driver.current_url

    driver.get(INVENTORY_URL)
    assert "inventory" not in driver.current_url

    login_page.wait_until_loaded()
    assert "You can only access '/inventory.html' when you are logged in" in login_page.get_error_message()



