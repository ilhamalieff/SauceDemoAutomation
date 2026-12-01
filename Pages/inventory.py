from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from Pages.base_page import BasePage


class InventoryPage(BasePage):

    title = (By.CSS_SELECTOR,"[data-test='title']")
    product_names = (By.CSS_SELECTOR,"[data-test='inventory-item-name']")
    product_prices = (By.CSS_SELECTOR,"[data-test='inventory-item-price']")
    sort_dropdown = (By.CSS_SELECTOR,"[data-test='product-sort-container']")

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








