from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from Pages.base_page import BasePage


class InventoryPage(BasePage):

    title = (By.CSS_SELECTOR,"[data-test='title']")
    product_names = (By.CSS_SELECTOR,"[data-test='inventory-item-name']")
    product_prices = (By.CSS_SELECTOR,"[data-test='inventory-item-price']")
    sort_dropdown = (By.CSS_SELECTOR,"[data-test='product-sort-container']")
    cart_badge = (By.CSS_SELECTOR,"[data-test='shopping-cart-badge']")
    cart_button = (By.CSS_SELECTOR,"[data-test='shopping-cart-link']")



    def get_title(self):
        return self.find(self.title).text

    def get_product_names(self):
        productNames = self.find_all(self.product_names)
        browserProductNames = []
        for productName in productNames:
            browserProductNames.append(productName.text)

        return browserProductNames


    def get_product_prices(self):
        productPrices = self.find_all(self.product_prices)
        browserProductPrices = []
        for productPrice in productPrices:
            browserProductPrices.append(productPrice.text)

        return browserProductPrices

    def open_product(self,product_name):
        locator = (By.LINK_TEXT,product_name)
        self.click(locator)

    def sort_by(self,option_text):
        dropdown = self.find(self.sort_dropdown)
        select = Select(dropdown)
        select.select_by_visible_text(option_text)

    def get_product_prices_as_numbers(self):
        prices = self.get_product_prices()
        number_prices = []
        for price in prices:
            clean_price = price.replace("$","")
            number_prices.append(float(clean_price))

        return number_prices

    def add_to_cart(self,product_name):
        lower_product_name = product_name.lower()
        replaced_product_name=lower_product_name.replace(" ","-")
        add_to_cart_button = (By.ID, "add-to-cart-" + replaced_product_name)
        self.click(add_to_cart_button)

    def get_cart_count(self):
        return int(self.find(self.cart_badge).text)

    def remove_from_cart(self,product_name):
        lower_product_name = product_name.lower()
        replaced_product_name = lower_product_name.replace(" ", "-")
        remove_to_cart_button = (By.ID, "remove-" + replaced_product_name)
        self.click(remove_to_cart_button)

    def open_cart(self):
        self.click(self.cart_button)







