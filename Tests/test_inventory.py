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

#Add sorting tests TC013-TC016

@pytest.mark.parametrize(
    "option, reverse",
    [("Name (A to Z)", False), ("Name (Z to A)", True)],
    ids=["A-Z", "Z-A"],
)
def test_sort_by_names(inventory_page, option, reverse):
    inventory_page.sort_by(option)
    actual_names = inventory_page.get_product_names()
    assert actual_names == sorted(actual_names, reverse=reverse)



@pytest.mark.parametrize(
    "option, reverse",
    [("Price (low to high)", False), ("Price (high to low)", True)],
    ids=["low to high", "high to low"],
)
def test_sort_by_prices(inventory_page, option, reverse):
    inventory_page.sort_by(option)
    actual_prices = inventory_page.get_product_prices_as_numbers()
    assert actual_prices == sorted(actual_prices, reverse=reverse)

