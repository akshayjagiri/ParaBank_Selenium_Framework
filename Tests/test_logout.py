
import pytest

from Pages.home_page import HomePage
from Pages.login_page import LoginPage


@pytest.mark.regression
def test_logout(authenticated_driver):

    home = HomePage(authenticated_driver)

    # Click Logout
    home.logout()

    # Verify login page is displayed
    login = LoginPage(authenticated_driver)

    assert login.is_visible(login.USERNAME)

    print("Logout successful")
