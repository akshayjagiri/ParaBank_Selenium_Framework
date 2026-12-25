from selenium.webdriver.common.by import By

from Pages.base_page import BasePage


class HomePage(BasePage):

    ACCOUNTS_OVERVIEW = (By.LINK_TEXT, "Accounts Overview" )

    OPEN_NEW_ACCOUNT = (  By.LINK_TEXT,"Open New Account")

    TRANSFER_FUNDS = ( By.LINK_TEXT, "Transfer Funds")

    BILL_PAY = (By.LINK_TEXT,"Bill Pay" )

    FIND_TRANSACTIONS = (By.LINK_TEXT,"Find Transactions" )

    UPDATE_CONTACT = (By.LINK_TEXT,"Update Contact Info")

    LOGOUT = (By.LINK_TEXT, "Log Out" )

    def open_accounts_overview(self):

        self.click(self.ACCOUNTS_OVERVIEW)

    def open_new_account(self):

        self.click(self.OPEN_NEW_ACCOUNT)

    def open_transfer_funds(self):

        self.click(self.TRANSFER_FUNDS)

    def open_bill_pay(self):

        self.click(self.BILL_PAY)

    def open_find_transactions(self):
        self.click((By.LINK_TEXT, "Find Transactions"))

    def open_update_contact_info(self):
        self.click((By.LINK_TEXT, "Update Contact Info"))

    def logout(self):
        self.click((By.LINK_TEXT, "Log Out"))

    def is_logged_in(self):

        return self.is_visible(self.LOGOUT)