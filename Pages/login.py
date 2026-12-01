from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from Utilities.config import BASE_URL


class LoginPage(BasePage) :
    username_input = (By.ID, "user-name")
    password_input = (By.ID, "password")
    submit_button = (By.ID, "login-button")
    error_message = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.driver.get(BASE_URL)


    def login (self,username,password):
        self.type(self.username_input, username)

        self.type(self.password_input, password)

        self.click(self.submit_button)

    def get_error_message(self):

       return self.find(self.error_message).text

    def get_password_type(self):

         element = self.find(self.password_input)

         return element.get_attribute("type")

    def wait_until_loaded(self):
        self.find(self.submit_button)








