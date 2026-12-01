from Utilities.products_data import PRODUCTS
from Pages.cart import CartPage
### Add cart tests TC017-TC018
def test_checking_badge_count(inventory_page):
    inventory_page.add_to_cart(PRODUCTS[0]["name"])
    assert inventory_page.get_cart_count() == 1

def test_multiple_product_badge_count(inventory_page):

    for product in PRODUCTS:
        inventory_page.add_to_cart(product["name"])

    assert inventory_page.get_cart_count() == len(PRODUCTS)

############## Add remove from inventory test TC019 #######################
def test_remove_product_from_inventory(inventory_page):
    inventory_page.add_to_cart(PRODUCTS[0]["name"])
    inventory_page.add_to_cart(PRODUCTS[1]["name"])
    inventory_page.remove_from_badge(PRODUCTS[0]["name"])
    assert inventory_page.get_cart_count() == 1


############## Add CartPage and TC020 cart contents test #######################
def test_product_names_in_shopping_cart(inventory_page,driver):
    expected_names = [PRODUCTS[0]["name"],PRODUCTS[1]["name"]]
    for product_name in expected_names:
        inventory_page.add_to_cart(product_name)
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.wait_until_loaded()
    assert cart_page.get_product_names() == expected_names


############## Add cart removal test TC021 #######################
def test_remove_product_from_cart(inventory_page,driver):
    inventory_page.add_to_cart(PRODUCTS[0]["name"])
    inventory_page.add_to_cart(PRODUCTS[1]["name"])
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.wait_until_loaded()
    cart_page.remove_from_cart(PRODUCTS[0]["name"])
    assert cart_page.get_product_names() == [PRODUCTS[1]["name"]]

############## Add continue shopping test TC022 #######################
def test_continue_shopping(inventory_page,driver):
    inventory_page.add_to_cart(PRODUCTS[1]["name"])
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.continue_shopping()
    inventory_page.wait_for_url("inventory")
    assert inventory_page.get_title() == "Products"

