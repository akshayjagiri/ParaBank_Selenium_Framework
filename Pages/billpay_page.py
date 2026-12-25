from selenium.webdriver.common.by import By

from Pages.base_page import BasePage


class BillPayPage(BasePage):

    PAYEE_NAME = ( By.NAME,"payee.name")

    ADDRESS = ( By.NAME, "payee.address.street")

    CITY = (
        By.NAME,
        "payee.address.city"
    )

    STATE = (
        By.NAME,
        "payee.address.state"
    )

    ZIP_CODE = (
        By.NAME,
        "payee.address.zipCode"
    )

    PHONE = (
        By.NAME,
        "payee.phoneNumber"
    )

    ACCOUNT_NUMBER = (
        By.NAME,
        "payee.accountNumber"
    )

    VERIFY_ACCOUNT = (
        By.NAME,
        "verifyAccount"
    )

    AMOUNT = (
        By.NAME,
        "amount"
    )

    SEND_PAYMENT = (
        By.CSS_SELECTOR,
        "input[value='Send Payment']"
    )

    SUCCESS_MESSAGE = (
        By.CSS_SELECTOR,
        "#billpayResult h1"
    )

    def pay_bill(self, customer):

        fields = [
            (self.PAYEE_NAME, customer["name"]),
            (self.ADDRESS, customer["address"]),
            (self.CITY, customer["city"]),
            (self.STATE, customer["state"]),
            (self.ZIP_CODE, customer["zip"]),
            (self.PHONE, customer["phone"]),
            (self.ACCOUNT_NUMBER, customer["account"]),
            (self.VERIFY_ACCOUNT, customer["account"]),
            (self.AMOUNT, str(customer["amount"]))
        ]

        for locator, value in fields:

            self.enter_text(locator, value)

        self.click(self.SEND_PAYMENT)

    def get_success_message(self):

        return self.get_text(self.SUCCESS_MESSAGE)