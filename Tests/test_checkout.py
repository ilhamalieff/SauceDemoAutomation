import pytest
from Utilities.checkout_data import CHECKOUT_POSITIVE,CHECKOUT_NEGATIVE
from Pages.checkout import CheckoutPage


########################  Add CheckoutPage and TC024 valid checkout test  ############
@pytest.mark.parametrize("case",CHECKOUT_POSITIVE, ids=[case["id"] for case in CHECKOUT_POSITIVE])
def test_valid_checkout(case,checkout_page,driver):
    checkout_page.checkout(case["name"],case["last-name"],case["postal-code"])
    checkout_page.wait_for_url("checkout-step-two")
    assert "checkout-step-two" in driver.current_url

#########################   Add checkout negative tests TC025-TC027 ######################
@pytest.mark.parametrize("case",CHECKOUT_NEGATIVE, ids=[case["id"] for case in CHECKOUT_NEGATIVE])
def test_invalid_checkout(case,checkout_page,driver):
    checkout_page.checkout(case["name"],case["last-name"],case["postal-code"])
    assert (case["expected_error"]) == checkout_page.get_error_message()

