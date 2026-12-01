from Utilities.products_data import PRODUCTS
def test_verify_selected_products(overview_page):
    actual_product_names = overview_page.get_product_names()
    expected_product_names = [PRODUCTS[0]["name"]]
    assert actual_product_names == expected_product_names


