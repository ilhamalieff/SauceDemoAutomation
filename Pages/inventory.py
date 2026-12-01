from selenium.webdriver.common.by import By

from Pages.base_page import BasePage


class InventoryPage(BasePage):

    title = (By.CSS_SELECTOR,"[data-test='title']")
    product_names = (By.CSS_SELECTOR,"[data-test='inventory-item-name']")
    product_prices = (By.CSS_SELECTOR,"[data-test='inventory-item-price']")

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





