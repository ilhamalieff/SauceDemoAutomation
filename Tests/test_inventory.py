def test_inventory_page_loaded(inventory_page):
    assert inventory_page.get_title()  == "Products"
    assert len(inventory_page.get_product_names()) == 6


