import logging

from pathlib import Path

import pytest

from selenium import webdriver

from selenium.webdriver.chrome.options import Options

from config.config import BASE_URL, USERNAME, PASSWORD

from Pages.login_page import LoginPage

from Utilities.screenshot import capture_screenshot


# Create required folders

for folder in ["reports", "screenshots", "logs"]:

    Path(folder).mkdir(
        parents=True,
        exist_ok=True
    )


# Logging configuration

logging.basicConfig(

    filename="logs/automation.log",

    level=logging.INFO,

    format="%(asctime)s - %(levelname)s - %(message)s",

    force=True
)


# Browser fixture

@pytest.fixture

def driver():

    options = Options()

    options.add_argument("--start-maximized")

    options.add_argument("--disable-notifications")

    browser = webdriver.Chrome(
        options=options
    )

    browser.implicitly_wait(0)

    yield browser

    browser.quit()


# Login fixture

@pytest.fixture

def authenticated_driver(driver):

    if USERNAME == "YOUR_USERNAME" or PASSWORD == "YOUR_PASSWORD":

        pytest.skip(
            "Configure your ParaBank credentials in config.py"
        )

    login = LoginPage(driver)

    login.open_application(BASE_URL)

    login.login(
        USERNAME,
        PASSWORD
    )

    assert login.is_login_successful(), "Login failed"

    return driver


# Failure screenshot hook

@pytest.hookimpl(hookwrapper=True)

def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        browser = item.funcargs.get("driver")

        if browser is None:

            browser = item.funcargs.get(
                "authenticated_driver"
            )

        if browser is not None:

            screenshot = capture_screenshot(
                browser,
                item.name
            )

            logging.error(
                "Test failed. Screenshot: %s",
                screenshot
            )