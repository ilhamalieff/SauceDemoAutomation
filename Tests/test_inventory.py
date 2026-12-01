import pytest
from Utilities.products_data import PRODUCTS
from Pages.product import ProductPage

def test_inventory_page_loaded(inventory_page):
    assert inventory_page.get_title()  == "Products"
    assert len(inventory_page.get_product_names()) == 6

def test_verify_product_names(inventory_page):
    expected_names = [product["name"] for product in PRODUCTS]
    assert inventory_page.get_product_names() == expected_names

def test_verify_product_prices(inventory_page):
    expected_prices = [product["price"] for product in PRODUCTS]
    assert inventory_page.get_product_prices() == expected_prices

#TC10

@pytest.mark.parametrize("product",PRODUCTS,ids=[product["name"] for product in PRODUCTS])
def test_verify_product_details(product,driver,inventory_page):
    inventory_page.open_product(product["name"])
    product_page = ProductPage(driver)
    product_page.wait_until_loaded()
    assert product_page.get_product_name() == product["name"]
    assert product_page.get_product_price() == product["price"]

#Add TC012 back navigation test
def test_verify_previous_page_loaded(inventory_page,driver):
    inventory_page.open_product(PRODUCTS[0]["name"])
    product_page = ProductPage(driver)
    product_page.wait_until_loaded()
    product_page.return_the_previous_page()
    assert inventory_page.get_title() == "Products"

