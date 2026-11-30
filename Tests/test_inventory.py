import pytest
from Utilities.products_data import PRODUCTS

def test_inventory_page_loaded(inventory_page):
    assert inventory_page.get_title()  == "Products"
    assert len(inventory_page.get_product_names()) == 6

def test_verify_product_names(inventory_page):
    expected_names = [product["name"] for product in PRODUCTS]
    assert inventory_page.get_product_names() == expected_names
