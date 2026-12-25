
import pytest

from Pages.home_page import HomePage
from Pages.accounts_page import AccountsPage


@pytest.mark.regression
def test_accounts_overview(authenticated_driver):

    home = HomePage(authenticated_driver)

    home.open_accounts_overview()

    accounts = AccountsPage(authenticated_driver)

    count = accounts.get_account_count()

    assert count >= 1

    print("Total Accounts:", count)


@pytest.mark.regression
def test_open_savings_account(authenticated_driver):

    home = HomePage(authenticated_driver)

    # Navigate to Open New Account page
    home.open_new_account()

    accounts = AccountsPage(authenticated_driver)

    # Create savings account and capture account number
    account_number = accounts.open_new_account("SAVINGS")

    # Verify account number
    assert account_number is not None
    assert account_number.strip() != ""

    print("New Savings Account Created:", account_number)


