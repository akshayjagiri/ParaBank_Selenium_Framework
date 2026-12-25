import pytest

from config.config import CUSTOMER

from Pages.home_page import HomePage

from Pages.billpay_page import BillPayPage


@pytest.mark.regression
def test_bill_payment(authenticated_driver):

    home = HomePage(authenticated_driver)

    home.open_bill_pay()

    billpay = BillPayPage(authenticated_driver)

    customer = {

        "name": "Demo Utility",

        "address": CUSTOMER["address"],

        "city": CUSTOMER["city"],

        "state": CUSTOMER["state"],

        "zip": CUSTOMER["zip_code"],

        "phone": CUSTOMER["phone"],

        "account": "123456789",

        "amount": 1
    }

    billpay.pay_bill(customer)

    message = billpay.get_success_message()

    assert "Bill Payment Complete" in message