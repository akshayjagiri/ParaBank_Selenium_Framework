
import pytest

from Pages.home_page import HomePage
from Pages.accounts_page import AccountsPage
from Pages.transfer_page import TransferPage


@pytest.mark.regression
def test_transfer_funds(authenticated_driver):

    home = HomePage(authenticated_driver)

    # Step 1: Create another savings account
    home.open_new_account()

    accounts = AccountsPage(authenticated_driver)
    new_account = accounts.open_new_account("SAVINGS")

    assert new_account is not None

    # Step 2: Navigate to Transfer Funds
    home.open_transfer_funds()

    # Step 3: Transfer money
    transfer = TransferPage(authenticated_driver)

    message = transfer.transfer_money(1)

    # Step 4: Verify successful transfer
    assert "Transfer Complete" in message

    print("Transfer Status:", message)
