from Utilities.config import INVENTORY_URL,BASE_URL

################# Add logout tests TC036-TC038 ###################

def test_verify_logout_successfully(logged_out,driver):
    assert driver.current_url == BASE_URL

def test_access_inventory_after_logout(logged_out,driver):
    driver.get(INVENTORY_URL)
    assert logged_out.get_error_message() == "Epic sadface: You can only access '/inventory.html' when you are logged in."

def test_verify_login_page(logged_out):
    assert logged_out.find(logged_out.username_input).is_displayed()
    assert logged_out.find(logged_out.password_input).is_displayed()
    assert logged_out.find(logged_out.submit_button).is_displayed()