
import pytest

from config.config import CUSTOMER
from Pages.home_page import HomePage
from Pages.contact_page import ContactPage


@pytest.mark.regression
def test_update_contact_info(authenticated_driver):

    home = HomePage(authenticated_driver)

    # Navigate to Update Contact Info
    home.open_update_contact_info()

    # Create ContactPage object
    contact = ContactPage(authenticated_driver)

    # Update customer details
    message = contact.update_contact_info(CUSTOMER)

    # Verify successful update
    assert "Profile Updated" in message

    print("Contact Information Updated:", message)
