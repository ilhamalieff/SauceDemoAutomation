import pytest
from Utilities.checkout_data import CHECKOUT_POSITIVE,CHECKOUT_NEGATIVE
from Pages.checkout import CheckoutPage

@pytest.mark.parametrize("case",CHECKOUT_POSITIVE, ids=[case["id"] for case in CHECKOUT_POSITIVE])
def test_valid_checkout(case,checkout_page,driver):
    checkout_page.checkout(case["name"],case["last-name"],case["postal-code"])
    checkout_page.wait_for_url("checkout-step-two")
    assert "checkout-step-two" in driver.current_url
