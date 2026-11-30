from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_valid_login(login_page,driver):
    login_page.login("standard_user","secret_sauce")
    wait = WebDriverWait(driver,10)
    wait.until(EC.url_contains("inventory"))

    assert "inventory" in driver.current_url

