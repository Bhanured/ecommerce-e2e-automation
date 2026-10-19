
import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


# Load environment variables from .env
load_dotenv()


@pytest.fixture
def logged_in_page(page: Page):
    """Return a page with a successfully logged-in user."""

    email = os.getenv("TEST_valid_EMAIL")
    password = os.getenv("TEST_valid_PASSWORD")

    if not email or not password:
        pytest.fail(
            "TEST_valid_EMAIL and TEST_valid_PASSWORD "
            "must be set in the .env file"
        )

    login_page = LoginPage(page)

    login_page.open_login()
    login_page.enter_email_login(email)
    login_page.enter_password_login(password)
    login_page.click_on_Login_button()

    # Confirm that login succeeded before returning the page.
    expect(login_page.logout_button).to_be_visible()

    return page
