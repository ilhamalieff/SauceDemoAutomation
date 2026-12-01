from selenium.webdriver.common.by import By

from Pages.base_page import BasePage
class ConfirmationPage(BasePage):
    complete_message = (By.CSS_SELECTOR,"[data-test='complete-header']")
    back_home_button = (By.ID,"back-to-products")

    def get_confirmation_message(self):
        return self.find(self.complete_message).text

    def back_to_products(self):
        self.click(self.back_home_button)

    def wait_until_loaded(self):
        self.find(self.back_home_button)

