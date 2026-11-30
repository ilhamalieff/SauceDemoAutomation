from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from Utilities.config import BASE_URL


class LoginPage(BasePage) :
    usernameInput = (By.ID, "user-name")
    passwordInput = (By.ID, "password")
    submitButton = (By.ID, "login-button")
    errorMessage = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.driver.get(BASE_URL)


    def login (self,username,password):
        self.type(self.usernameInput,username)

        self.type(self.passwordInput,password)

        self.click(self.submitButton)

    def get_error_message(self):

       return self.find(self.errorMessage).text

    def get_password_type(self):

         element = self.find(self.passwordInput)

         return element.get_attribute("type")








