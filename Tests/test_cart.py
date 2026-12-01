from Utilities.products_data import PRODUCTS

### Add cart tests TC017-TC018
def test_checking_badge_count(inventory_page):
    inventory_page.add_to_cart(PRODUCTS[0]["name"])
    assert inventory_page.get_cart_count() == 1

def test_multiple_product_badge_count(inventory_page):

    for product in PRODUCTS:
        inventory_page.add_to_cart(product["name"])

    assert inventory_page.get_cart_count() == len(PRODUCTS)

