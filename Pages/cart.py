from selenium.webdriver.common.by import By

from Pages.base_page import BasePage
class CartPage(BasePage):
    product_names = (By.CSS_SELECTOR,"[data-test='inventory-item-name']")
    checkout_button = (By.ID,"checkout")
    continue_shopping_button = (By.ID,"continue-shopping")

    def wait_until_loaded(self):
        self.find(self.checkout_button)

    def get_product_names(self):
        elements = self.find_all(self.product_names)
        browser_product_names = []
        for product_name in elements:
            browser_product_names.append(product_name.text)

        return browser_product_names

    def remove_from_cart(self,product_name):
        id_part = self.to_id_part(product_name)
        remove_to_cart_button = (By.ID, "remove-" + id_part)
        self.click(remove_to_cart_button)

    def continue_shopping(self):
        self.click(self.continue_shopping_button)

    def checkout(self):
        self.click(self.checkout_button)
