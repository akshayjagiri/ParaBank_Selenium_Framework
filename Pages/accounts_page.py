
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from Pages.base_page import BasePage


class AccountsPage(BasePage):

    ACCOUNT_TABLE = (By.ID, "accountTable")
    ACCOUNT_ROWS = (By.CSS_SELECTOR, "#accountTable tbody tr")

    ACCOUNT_TYPE = (By.ID, "type")
    FROM_ACCOUNT = (By.ID, "fromAccountId")

    OPEN_ACCOUNT_BUTTON = (
        By.CSS_SELECTOR,
        "input[value='Open New Account']"
    )

    NEW_ACCOUNT_ID = (By.ID, "newAccountId")

    def get_account_count(self):

        self.wait.until(
            lambda driver: len(
                driver.find_elements(*self.ACCOUNT_ROWS)
            ) > 0
        )

        return len(
            self.find_elements(self.ACCOUNT_ROWS)
        )

    def open_new_account(self, account_type="SAVINGS"):

        # Step 1: Select account type
        type_dropdown = self.wait.until(
            EC.element_to_be_clickable(self.ACCOUNT_TYPE)
        )

        Select(type_dropdown).select_by_visible_text(
            account_type.upper()
        )

        # Step 2: Wait for available source accounts
        def get_valid_options(driver):

            dropdown = Select(
                driver.find_element(*self.FROM_ACCOUNT)
            )

            valid_options = [
                option for option in dropdown.options
                if option.get_attribute("value")
                and option.get_attribute("value").strip()
            ]

            return valid_options if valid_options else False

        valid_options = self.wait.until(get_valid_options)

        # Step 3: Select first available account
        first_account_value = valid_options[0].get_attribute(
            "value"
        )

        Select(
            self.driver.find_element(*self.FROM_ACCOUNT)
        ).select_by_value(first_account_value)

        self.logger.info(
            "Selected source account: %s",
            first_account_value
        )

        # Step 4: Click Open New Account
        self.click(self.OPEN_ACCOUNT_BUTTON)

        # Step 5: Wait for newly created account number
        account_number = self.wait.until(
            EC.visibility_of_element_located(self.NEW_ACCOUNT_ID)
        )

        # Step 6: Capture account number
        account_number_text = account_number.text.strip()

        self.logger.info(
            "New account created: %s",
            account_number_text
        )

        return account_number_text

    def get_new_account_number(self):

        return self.get_text(self.NEW_ACCOUNT_ID)
