from selenium.webdriver.common.by import By

from Pages.base_page import BasePage

class CheckoutPage(BasePage):
    name_input = (By.ID,"first-name")
    lastname_input = (By.ID,"last-name")
    postalcode_input = (By.ID,"postal-code")
    error_message = (By.CSS_SELECTOR,"[data-test='error']")
    continue_button = (By.ID, "continue")
    cancel_button = (By.ID,"cancel")

    def checkout(self,name,lastname,postalcode):
        self.type(self.name_input,name)
        self.type(self.lastname_input, lastname)
        self.type(self.postalcode_input, postalcode)
        self.click(self.continue_button)

    def get_error_message(self):
       return self.find(self.error_message).text

