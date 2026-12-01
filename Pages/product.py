from selenium.webdriver.common.by import By

from Pages.base_page import BasePage
class ProductPage(BasePage):
    product_name = (By.CSS_SELECTOR,"[data-test='inventory-item-name']")
    product_price = (By.CSS_SELECTOR,"[data-test='inventory-item-price']")
    back_to_product = (By.ID,"back-to-products")

    def get_product_name(self):
       return self.find(self.product_name).text

    def get_product_price(self):
       return self.find(self.product_price).text

    def wait_until_loaded(self):
        self.find(self.back_to_product)

    def return_the_previous_page(self):
        self.click(self.back_to_product)

