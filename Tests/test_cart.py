from Utilities.products_data import PRODUCTS
def test_checking_badge_count(inventory_page):
    inventory_page.add_to_cart(PRODUCTS[0]["name"])
    assert inventory_page.get_cart_count() == 1

