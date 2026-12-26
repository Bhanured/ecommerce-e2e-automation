
import os
from pathlib import Path
from typing import Iterator

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Browser, Page, expect

from pages.login_page import LoginPage


# Load environment variables from .env
load_dotenv()

AUTH_STATE_DIR = Path(__file__).parent / ".auth"


@pytest.fixture(scope="session")
def auth_state(
    browser: Browser, pytestconfig, request: pytest.FixtureRequest
) -> str:
    """Log in once and save the authenticated state for this pytest worker."""

    email = os.getenv("TEST_valid_EMAIL")
    password = os.getenv("TEST_valid_PASSWORD")

    if not email or not password:
        pytest.fail(
            "TEST_valid_EMAIL and TEST_valid_PASSWORD "
            "must be set in the .env file"
        )

    AUTH_STATE_DIR.mkdir(parents=True, exist_ok=True)
    worker_id = getattr(request.config, "workerinput", {}).get(
        "workerid", "master"
    )
    auth_state_path = AUTH_STATE_DIR / f"auth-{worker_id}.json"
    context = browser.new_context(base_url=pytestconfig.getini("base_url"))

    try:
        page = context.new_page()
        login_page = LoginPage(page)

        login_page.open_login()
        login_page.enter_email_login(email)
        login_page.enter_password_login(password)
        login_page.click_on_Login_button()

        # Save state only after confirming that the login succeeded.
        expect(login_page.logout_button).to_be_visible()
        context.storage_state(path=str(auth_state_path))
    finally:
        context.close()

    return str(auth_state_path)


@pytest.fixture
def logged_in_page(
    browser: Browser, auth_state: str, pytestconfig
) -> Iterator[Page]:
    """Provide an isolated page initialized with the saved login state."""

    context = browser.new_context(
        storage_state=auth_state,
        base_url=pytestconfig.getini("base_url"),
    )
    try:
        page = context.new_page()
        page.goto("/")
        yield page
    finally:
        context.close()
