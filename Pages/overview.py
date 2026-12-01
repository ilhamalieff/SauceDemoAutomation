from selenium.webdriver.common.by import By

from Pages.base_page import BasePage
class OverviewPage(BasePage):
    subtotal = (By.CSS_SELECTOR,"[data-test='subtotal-label']")
    tax_label = (By.CSS_SELECTOR,"[data-test='tax-label']")
    total_label = (By.CSS_SELECTOR,"[data-test='total-label']")
    product_names = (By.CSS_SELECTOR,"[data-test='inventory-item-name']")
    product_prices = (By.CSS_SELECTOR,"[data-test='inventory-item-price']")
    finish_button = (By.ID,"finish")
    cancel_button = (By.ID,"cancel")

    def get_subtotal(self):
        subtotal_price = self.to_float_part(self.find(self.subtotal))
        return subtotal_price

    def get_tax(self):
        tax_price = self.to_float_part(self.find(self.tax_label))
        return tax_price

    def get_total(self):
        total_label_price = self.to_float_part(self.find(self.total_label))
        return total_label_price

    def wait_until_loaded(self):
        self.find(self.finish_button)

    def get_product_names(self):
        elements = self.find_all(self.product_names)
        browser_product_names = []
        for product_name in elements:
            browser_product_names.append(product_name.text)

        return browser_product_names

    def finish(self):
        self.click(self.finish_button)

