import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.test_data import LOGIN_NEGATIVE,LOGIN_POSITIVE

@pytest.mark.parametrize("case",LOGIN_POSITIVE,ids=[case["id"] for case in LOGIN_POSITIVE])
def test_valid_login(case,login_page,driver):
    login_page.login(case["username"],case["password"])
    wait = WebDriverWait(driver,10)
    wait.until(EC.url_contains("inventory"))
    assert "inventory" in driver.current_url


@pytest.mark.parametrize("case",LOGIN_NEGATIVE,ids=[case["id"] for case in LOGIN_NEGATIVE])
def test_negative_login(login_page,case):
    login_page.login(case["username"],case["password"])
    assert (case["expected_error"]) == login_page.get_error_message()

def test_password_is_masked(login_page):
    assert login_page.get_password_type() == "password"



