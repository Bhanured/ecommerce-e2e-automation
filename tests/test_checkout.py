
from datetime import datetime

import pytest

from playwright.sync_api import expect
from pages.checkout import checkOut


def generate_unique_email():
    return (
        f"john.doe.{datetime.now().strftime('%Y%m%d%H%M%S%f')}"
        "@example.com"
    )

@pytest.mark.order(19)
def test_verify_error_message_on_missing_fields(logged_in_page):
    checkout = checkOut(logged_in_page)

    checkout.opencheckout()
    checkout.select_billing_address("New Address")

    # Leave required fields empty.
    checkout.first_name.fill("")
    checkout.last_name.fill("")
    checkout.email.fill("")

    checkout.click_continue()

    # Verify that required-field validation appears.
    expect(checkout.first_name_error).to_be_visible()
    expect(checkout.last_name_error).to_be_visible()
    expect(checkout.email_error).to_be_visible()

    errors = checkout.capture_billing_address_errors()

    assert "First name is required." in errors.get("first_name", "")
    assert "Last name is required." in errors.get("last_name", "")
    assert "Email is required." in errors.get("email", "")

@pytest.mark.order(20)
def test_verify_checkout_Billing(logged_in_page):
    checkout = checkOut(logged_in_page)

    checkout.opencheckout()
    checkout.get_list_of_aaddress()

    checkout.select_existing_or_create_new_address(
        "New Address",
        {
            "first_name": "John",
            "last_name": "Doe",
            "email": generate_unique_email(),
            "country": "1",
            "city": "New York",
            "address1": "123 Main Street",
            "zip_code": "10001",
            "phone_number": "2125550100",
        },
    )

    checkout.click_continue()

    checkout.select_shipping_address(
        "John Doe, 123 Main Street, New York 10001, United States"
    )

    checkout.select_shiipping_method("2nd Day Air")
    checkout.select_payment_methods("Cash")

    checkout.click_ON_button2_payment()
    checkout.confirm_order()

    assert checkout.capture_success_messageof_order() is True
