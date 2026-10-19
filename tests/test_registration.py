
from playwright.sync_api import Page, expect

from pages.register_page import RegisterPage
from test_data.test_data import generate_unique_email


def fill_valid_registration_details(register_page, email=None):
    """Fill the common fields required for registration."""

    register_page.select_male()
    register_page.enter_first_name("Bhanu")
    register_page.enter_last_name("Reddy")
    register_page.enter_email(email or generate_unique_email())


# 1. Registration with valid details
def test_registration_with_valid_details(page: Page):
    register_page = RegisterPage(page)
    register_page.open()

    fill_valid_registration_details(register_page)
    register_page.enter_password("Test@12345")
    register_page.enter_confirm_password("Test@12345")

    register_page.click_register()

    expect(register_page.registration_success_message).to_contain_text(
        "Your registration completed"
    )


# 2. Registration with required fields missing
def test_registration_required_fields(page: Page):
    register_page = RegisterPage(page)
    register_page.open()

    register_page.click_register()

    expect(register_page.first_name_error).to_be_visible()
    expect(register_page.last_name_error).to_be_visible()
    expect(register_page.email_error).to_be_visible()
    expect(register_page.password_error).to_be_visible()
    expect(register_page.confirm_password_error).to_be_visible()


# 3. Password and confirmation do not match
def test_password_mismatch(page: Page):
    register_page = RegisterPage(page)
    register_page.open()

    fill_valid_registration_details(register_page)
    register_page.enter_password("Bhanu@12")
    register_page.enter_confirm_password("Bhanu@32")

    register_page.click_register()

    expect(register_page.confirm_password_error).to_be_visible()


# 4. Invalid email format
def test_invalid_email_error(page: Page):
    register_page = RegisterPage(page)
    register_page.open()

    register_page.enter_email("Bhanu!")

    register_page.click_register()

    expect(register_page.email_error).to_be_visible()
    expect(register_page.email_error).to_have_text("Wrong email")


# 5. Registration with an existing email
def test_existing_email_error(page: Page):
    register_page = RegisterPage(page)
    register_page.open()

    fill_valid_registration_details(
        register_page,
        email="bhanu_test_12345@example.com",
    )
    register_page.enter_password("ExistingEmail123")
    register_page.enter_confirm_password("ExistingEmail123")

    register_page.click_register()

    expect(register_page.register_existing_user).to_contain_text(
        "The specified email already exists"
    )


# 6. Password shorter than six characters
def test_password_less_than_6_characters(page: Page):
    register_page = RegisterPage(page)
    register_page.open()

    fill_valid_registration_details(register_page)
    register_page.enter_password("12345")
    register_page.enter_confirm_password("12345")

    register_page.click_register()

    expect(register_page.password_error).to_have_text(
        "The password should have at least 6 characters."
    )


# 7. Password exactly six characters
def test_password_exactly_6_characters(page: Page):
    register_page = RegisterPage(page)
    register_page.open()

    fill_valid_registration_details(register_page)
    register_page.enter_password("123456")
    register_page.enter_confirm_password("123456")

    register_page.click_register()

    expect(register_page.registration_success_message).to_contain_text(
        "Your registration completed"
    )


# 8. Confirmation differs by one character
def test_confirm_password_one_character_mismatch(page: Page):
    register_page = RegisterPage(page)
    register_page.open()

    fill_valid_registration_details(register_page)
    register_page.enter_password("123456")
    register_page.enter_confirm_password("12a345")

    register_page.click_register()

    expect(register_page.confirm_password_error).to_be_visible()
