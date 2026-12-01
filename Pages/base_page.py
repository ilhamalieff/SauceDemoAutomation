from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from Utilities.config import TIMEOUT
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    menu_button = (By.ID,"react-burger-menu-btn")
    logout_link = (By.CSS_SELECTOR,"[data-test='logout-sidebar-link']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def find (self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self,locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def click (self,locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type (self,locator,text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def wait_for_url(self,part):
        self.wait.until(EC.url_contains(part))

    def to_id_part(self,name):
        lower_product_name = name.lower()
        replaced_product_name = lower_product_name.replace(" ", "-")
        return replaced_product_name

    def to_float_part(self, element):
        text = element.text
        parts = text.split("$")
        amount = float(parts[1])
        return amount

    def logout(self):
        self.click(self.menu_button)
        self.click(self.logout_link)




