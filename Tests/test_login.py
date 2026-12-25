import pytest

from config.config import BASE_URL, USERNAME, PASSWORD

from Pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_page(driver):

    login = LoginPage(driver)

    login.open_application(BASE_URL)

    assert "ParaBank" in driver.title


@pytest.mark.smoke
def test_valid_login(authenticated_driver):

    login = LoginPage(authenticated_driver)

    assert login.is_login_successful()


def test_invalid_login(driver):

    login = LoginPage(driver)

    login.open_application(BASE_URL)

    login.login(
        "invalid_user",
        "wrong_password"
    )

    error = login.get_error_message()

    assert "could not be verified" in error.lower()