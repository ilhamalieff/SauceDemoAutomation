from selenium.webdriver.support.ui import WebDriverWait
from Utilities.config import TIMEOUT
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def find (self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click (self,locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type (self,locator,text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)






