
import os

import pytest
from playwright.sync_api import Page, expect
from dotenv import load_dotenv

from pages.login_page import LoginPage


load_dotenv()

VALID_EMAIL = os.getenv("TEST_valid_EMAIL")
VALID_PASSWORD = os.getenv("TEST_valid_PASSWORD")
INVALID_EMAIL = os.getenv("TEST_invalid_EMAIL")
INVALID_PASSWORD = os.getenv("TEST_invalid_PASSWORD")


def validate_credentials(*credential_names):
    """Fail clearly if required environment variables are missing."""

    credentials = {
        "TEST_valid_EMAIL": VALID_EMAIL,
        "TEST_valid_PASSWORD": VALID_PASSWORD,
        "TEST_invalid_EMAIL": INVALID_EMAIL,
        "TEST_invalid_PASSWORD": INVALID_PASSWORD,
    }

    missing = [
        name
        for name in credential_names
        if not credentials.get(name)
    ]

    if missing:
        pytest.fail(
            f"Missing environment variables in .env: {', '.join(missing)}"
        )

@pytest.mark.order(1)
@pytest.mark.smoke
# 1. Login with valid credentials
def test_login_valid_credentials(page: Page):
    validate_credentials("TEST_valid_EMAIL", "TEST_valid_PASSWORD")

    login_page = LoginPage(page)
    login_page.open_login()
    login_page.enter_email_login(VALID_EMAIL)
    login_page.enter_password_login(VALID_PASSWORD)
    login_page.click_on_Login_button()

    expect(login_page.account_name_login).to_have_text(
        VALID_EMAIL, timeout=5000
    )

@pytest.mark.order(2)
# 2. Login with an invalid or unregistered email
def test_login_with_invalid_email(page: Page):
    validate_credentials("TEST_invalid_EMAIL")

    login_page = LoginPage(page)
    login_page.open_login()
    login_page.enter_email_login(INVALID_EMAIL)
    login_page.click_on_Login_button()

    expect(
        login_page.incorrent_credentials_login
    ).to_be_visible(timeout=5000)

    expect(
        login_page.incorrent_credentials_login
    ).to_contain_text("No customer account found")

@pytest.mark.order(3)
@pytest.mark.regression
# 3. Valid email with an invalid password
def test_login_with_valid_email_invalid_password(page: Page):
    validate_credentials("TEST_valid_EMAIL", "TEST_invalid_PASSWORD")

    login_page = LoginPage(page)
    login_page.open_login()
    login_page.enter_email_login(VALID_EMAIL)
    login_page.enter_password_login(INVALID_PASSWORD)
    login_page.click_on_Login_button()

    expect(
        login_page.incorrent_credentials_login
    ).to_be_visible(timeout=5000)

@pytest.mark.order(4)
# 4. Login with a non-registered user
def test_login_non_registered_user(page: Page):
    validate_credentials("TEST_invalid_EMAIL", "TEST_valid_PASSWORD")

    login_page = LoginPage(page)
    login_page.open_login()
    login_page.enter_email_login(INVALID_EMAIL)
    login_page.enter_password_login(VALID_PASSWORD)
    login_page.click_on_Login_button()

    expect(
        login_page.incorrent_credentials_login
    ).to_be_visible(timeout=5000)

    expect(
        login_page.incorrent_credentials_login
    ).to_contain_text("No customer account found")

@pytest.mark.order(5)
# 5. Verify the Remember me checkbox
def test_checkbox_on_remember(page: Page):
    login_page = LoginPage(page)
    login_page.open_login()
    login_page.click_on_checkbox_remember_me()

    expect(login_page.Remember_me_login).to_be_checked()
