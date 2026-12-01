from Utilities.products_data import PRODUCTS

######################### Add OverviewPage, overview fixture and TC029 #######################
def test_verify_selected_products(overview_page):
    actual_product_names = overview_page.get_product_names()
    expected_product_names = [PRODUCTS[0]["name"]]
    assert actual_product_names == expected_product_names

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
