
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from Pages.base_page import BasePage


class TransferPage(BasePage):

    AMOUNT = (By.ID, "amount")
    FROM_ACCOUNT = (By.ID, "fromAccountId")
    TO_ACCOUNT = (By.ID, "toAccountId")

    TRANSFER_BUTTON = (
        By.CSS_SELECTOR,
        "input[value='Transfer']"
    )

    SUCCESS_MESSAGE = (By.ID, "showResult")

    def get_valid_account_options(self, locator):

        def available_options(driver):

            dropdown = Select(
                driver.find_element(*locator)
            )

            options = [
                option for option in dropdown.options
                if option.get_attribute("value")
                and option.get_attribute("value").strip()
            ]

            return options if len(options) >= 2 else False

        return self.wait.until(available_options)

    def transfer_money(self, amount):

        # Step 1: Wait for source and destination accounts
        from_options = self.get_valid_account_options(
            self.FROM_ACCOUNT
        )

        to_options = self.get_valid_account_options(
            self.TO_ACCOUNT
        )

        # Step 2: Select source account
        from_account = from_options[0].get_attribute("value")

        Select(
            self.driver.find_element(*self.FROM_ACCOUNT)
        ).select_by_value(from_account)

        # Step 3: Select a different destination account
        to_account = next(
            option.get_attribute("value")
            for option in to_options
            if option.get_attribute("value") != from_account
        )

        Select(
            self.driver.find_element(*self.TO_ACCOUNT)
        ).select_by_value(to_account)

        self.logger.info(
            "From account: %s | To account: %s",
            from_account,
            to_account
        )

        # Step 4: Enter transfer amount
        self.enter_text(self.AMOUNT, str(amount))

        # Step 5: Click Transfer
        self.click(self.TRANSFER_BUTTON)

        # Step 6: Wait for successful transfer message
        success = self.wait.until(
            EC.visibility_of_element_located(
                self.SUCCESS_MESSAGE
            )
        )

        message = success.text.strip()

        self.logger.info(
            "Transfer result: %s",
            message
        )

        return message
