
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from Pages.base_page import BasePage


class TransactionsPage(BasePage):

    ACCOUNT_ID = (By.ID, "accountId")
    TRANSACTION_ID = (By.ID, "transactionId")
    DATE = (By.ID, "transactionDate")
    FROM_DATE = (By.ID, "fromDate")
    TO_DATE = (By.ID, "toDate")

    FIND_BY_ID_BUTTON = (
        By.ID, "findById"
    )

    FIND_BY_DATE_BUTTON = (
        By.ID, "findByDate"
    )

    FIND_BY_DATE_RANGE_BUTTON = (
        By.ID, "findByDateRange"
    )

    TRANSACTION_RESULTS = (
        By.ID, "transactionTable"
    )

    def search_by_transaction_id(self, transaction_id):

        self.enter_text(self.TRANSACTION_ID, str(transaction_id))
        self.click(self.FIND_BY_ID_BUTTON)

        return self.wait.until(
            EC.visibility_of_element_located(
                self.TRANSACTION_RESULTS
            )
        )

    def search_by_date(self, date):

        self.enter_text(self.DATE, date)
        self.click(self.FIND_BY_DATE_BUTTON)

        return self.wait.until(
            EC.visibility_of_element_located(
                self.TRANSACTION_RESULTS
            )
        )

    def search_by_date_range(self, from_date, to_date):

        self.enter_text(self.FROM_DATE, from_date)
        self.enter_text(self.TO_DATE, to_date)
        self.click(self.FIND_BY_DATE_RANGE_BUTTON)

        return self.wait.until(
            EC.visibility_of_element_located(
                self.TRANSACTION_RESULTS
            )
        )
