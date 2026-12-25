
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from Pages.base_page import BasePage


class ContactPage(BasePage):

    FIRST_NAME = (By.ID, "customer.firstName")
    LAST_NAME = (By.ID, "customer.lastName")
    ADDRESS = (By.ID, "customer.address.street")
    CITY = (By.ID, "customer.address.city")
    STATE = (By.ID, "customer.address.state")
    ZIP_CODE = (By.ID, "customer.address.zipCode")
    PHONE = (By.ID, "customer.phoneNumber")

    UPDATE_BUTTON = (
        By.CSS_SELECTOR,
        "input[value='Update Profile']"
    )

    SUCCESS_MESSAGE = (
        By.ID,
        "updateProfileResult"
    )

    def update_contact_info(self, customer):

        self.enter_text(self.FIRST_NAME, customer["first_name"])
        self.enter_text(self.LAST_NAME, customer["last_name"])
        self.enter_text(self.ADDRESS, customer["address"])
        self.enter_text(self.CITY, customer["city"])
        self.enter_text(self.STATE, customer["state"])
        self.enter_text(self.ZIP_CODE, customer["zip_code"])
        self.enter_text(self.PHONE, customer["phone"])

        self.click(self.UPDATE_BUTTON)

        result = self.wait.until(
            EC.visibility_of_element_located(
                self.SUCCESS_MESSAGE
            )
        )

        return result.text.strip()
