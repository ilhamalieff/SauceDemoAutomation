from Utilities.products_data import PRODUCTS
from Pages.inventory import InventoryPage

######################### Add OverviewPage, overview fixture and TC029 #######################
def test_verify_selected_products(overview_page):
    actual_product_names = overview_page.get_product_names()
    expected_product_names = [PRODUCTS[0]["name"]]
    assert actual_product_names == expected_product_names

######################## Add overview price tests TC030-TC032 #########################
def test_verify_subtotal(overview_page):
    actual_price = overview_page.get_subtotal()
    price_text = PRODUCTS[0]["price"]
    expected_price = float(price_text.replace("$",""))
    assert actual_price == expected_price

def test_verify_tax(overview_page):
    actual_tax = overview_page.get_tax()
    expected_tax = round(overview_page.get_subtotal()*0.08,2)
    assert actual_tax == expected_tax

def test_verify_total(overview_page):
    actual_total = overview_page.get_total()
    expected_total = round(overview_page.get_subtotal() + overview_page.get_tax(),2)
    assert actual_total == expected_total

################### Add ConfirmationPage and TC033-TC035 #####################

def test_verify_successful_message(overview_page,driver):
    overview_page.finish()
    overview_page.wait_for_url("checkout-complete")
    assert "checkout-complete" in driver.current_url

def test_verify_confirmation_message(confirmation_page):
    assert confirmation_page.get_confirmation_message() == "Thank you for your order!"

def test_return_to_products(confirmation_page,driver):
    confirmation_page.back_to_products()
    confirmation_page.wait_for_url("inventory")
    assert InventoryPage(driver).get_title() == "Products"

