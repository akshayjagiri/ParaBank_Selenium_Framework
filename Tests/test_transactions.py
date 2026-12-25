
import pytest

from Pages.home_page import HomePage
from Pages.transactions_page import TransactionsPage


@pytest.mark.regression
def test_find_transactions_page(authenticated_driver):

    home = HomePage(authenticated_driver)

    home.open_find_transactions()

    transactions = TransactionsPage(authenticated_driver)

    assert transactions.is_visible(
        transactions.ACCOUNT_ID
    )

    print("Find Transactions page opened successfully")
