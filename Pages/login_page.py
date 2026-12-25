from selenium.webdriver.common.by import By

from Pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME = (By.NAME, "username")

    PASSWORD = (By.NAME, "password")

    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        "input[value='Log In']"
    )

    ERROR_MESSAGE = (
        By.CSS_SELECTOR,
        "#rightPanel .error"
    )

    LOGOUT_LINK = (
        By.LINK_TEXT,
        "Log Out"
    )

    def open_application(self, url):

        self.driver.get(url)

    def login(self, username, password):

        self.enter_text(self.USERNAME, username)

        self.enter_text(self.PASSWORD, password)

        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):

        return self.get_text(self.ERROR_MESSAGE)

    def is_login_successful(self):

        return self.is_visible(self.LOGOUT_LINK)